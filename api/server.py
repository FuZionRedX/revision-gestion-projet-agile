#!/usr/bin/env python3
"""API des comptes du site de révision : un pseudo, un mot de passe, et la progression en JSON.

Écoute sur 127.0.0.1 (Nginx lui transmet les requêtes /api/). Python standard uniquement :
http.server, sqlite3 et hashlib.scrypt pour les mots de passe.

Routes :
  POST /api/register   {pseudo, mdp}  -> {token, pseudo}
  POST /api/login      {pseudo, mdp}  -> {token, pseudo}
  POST /api/logout     (Bearer)       -> {ok}
  GET  /api/progress   (Bearer)       -> {data, updated}
  PUT  /api/progress   (Bearer) {data} -> {updated}
  GET  /api/health                    -> {ok}
"""
import hashlib
import hmac
import json
import os
import re
import secrets
import sqlite3
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST = os.environ.get("REVISION_HOST", "127.0.0.1")
PORT = int(os.environ.get("REVISION_PORT", "8095"))
STATE_DIR = os.environ.get("STATE_DIRECTORY", os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.environ.get("REVISION_DB", os.path.join(STATE_DIR, "revision.db"))

MAX_BODY = 256 * 1024          # taille maximale d'une requête
SESSION_DAYS = 90              # durée d'une connexion
PSEUDO_RE = re.compile(r"^[A-Za-z0-9_.-]{3,20}$")
MDP_MIN, MDP_MAX = 4, 100
KEY_RE = re.compile(r"^gpa-[A-Za-z0-9_-]{1,40}$")   # clés de progression acceptées
RATE_MAX, RATE_WINDOW = 20, 600  # 20 tentatives de connexion / création par IP et par 10 min

_db_lock = threading.Lock()
_db = sqlite3.connect(DB_PATH, check_same_thread=False, timeout=10)
_db.execute("PRAGMA foreign_keys = ON")
_db.execute("PRAGMA journal_mode = WAL")
_db.executescript(
    """
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY,
        pseudo TEXT NOT NULL UNIQUE COLLATE NOCASE,
        salt BLOB NOT NULL,
        hash BLOB NOT NULL,
        created REAL NOT NULL);
    CREATE TABLE IF NOT EXISTS sessions(
        token_hash TEXT PRIMARY KEY,
        user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
        expires REAL NOT NULL);
    CREATE TABLE IF NOT EXISTS progress(
        user_id INTEGER PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
        data TEXT NOT NULL,
        updated REAL NOT NULL);
    """
)
_db.execute("DELETE FROM sessions WHERE expires < ?", (time.time(),))
_db.commit()

_rate = {}
_rate_lock = threading.Lock()


class ApiError(Exception):
    def __init__(self, code, msg):
        super().__init__(msg)
        self.code, self.msg = code, msg


def sql(query, args=(), one=False, commit=False):
    with _db_lock:
        cur = _db.execute(query, args)
        rows = cur.fetchall()
        if commit:
            _db.commit()
        return (rows[0] if rows else None) if one else rows


def hash_mdp(mdp, salt):
    return hashlib.scrypt(mdp.encode(), salt=salt, n=2**14, r=8, p=1, dklen=32)


def token_hash(token):
    return hashlib.sha256(token.encode()).hexdigest()


def new_session(user_id):
    token = secrets.token_urlsafe(32)
    sql("INSERT INTO sessions(token_hash, user_id, expires) VALUES (?,?,?)",
        (token_hash(token), user_id, time.time() + SESSION_DAYS * 86400), commit=True)
    return token


def check_rate(ip):
    now = time.time()
    with _rate_lock:
        hits = [t for t in _rate.get(ip, []) if now - t < RATE_WINDOW]
        if len(hits) >= RATE_MAX:
            _rate[ip] = hits
            raise ApiError(429, "Trop de tentatives, réessaie dans quelques minutes.")
        hits.append(now)
        _rate[ip] = hits


def credentials(body):
    pseudo = str(body.get("pseudo", "")).strip()
    mdp = str(body.get("mdp", ""))
    if not PSEUDO_RE.match(pseudo):
        raise ApiError(400, "Pseudo : 3 à 20 caractères, lettres, chiffres, point, tiret ou _.")
    if not MDP_MIN <= len(mdp) <= MDP_MAX:
        raise ApiError(400, f"Mot de passe : au moins {MDP_MIN} caractères.")
    return pseudo, mdp


class Handler(BaseHTTPRequestHandler):
    server_version = "revision-api"
    sys_version = ""

    def log_message(self, fmt, *args):  # journal discret : méthode, chemin, code
        pass

    # --- outils -------------------------------------------------------------
    def client_ip(self):
        return self.headers.get("X-Real-IP") or self.client_address[0]

    def send_json(self, code, obj):
        body = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        length = int(self.headers.get("Content-Length") or 0)
        if length > MAX_BODY:
            raise ApiError(413, "Données trop volumineuses.")
        raw = self.rfile.read(length) if length else b"{}"
        try:
            obj = json.loads(raw)
        except ValueError:
            raise ApiError(400, "JSON invalide.")
        if not isinstance(obj, dict):
            raise ApiError(400, "JSON invalide.")
        return obj

    def current_user(self):
        auth = self.headers.get("Authorization", "")
        if not auth.startswith("Bearer "):
            raise ApiError(401, "Non connecté.")
        th = token_hash(auth[7:].strip())
        row = sql("SELECT u.id, u.pseudo, s.expires FROM sessions s JOIN users u ON u.id = s.user_id "
                  "WHERE s.token_hash = ?", (th,), one=True)
        if not row or row[2] < time.time():
            raise ApiError(401, "Session expirée, reconnecte-toi.")
        return row[0], row[1], th

    # --- routes -------------------------------------------------------------
    def route(self, method):
        path = self.path.split("?", 1)[0].rstrip("/")
        if path.startswith("/api"):
            path = path[4:]
        try:
            if method == "GET" and path == "/health":
                return self.send_json(200, {"ok": True})
            if method == "POST" and path == "/register":
                return self.register()
            if method == "POST" and path == "/login":
                return self.login()
            if method == "POST" and path == "/logout":
                return self.logout()
            if method == "GET" and path == "/progress":
                return self.get_progress()
            if method == "PUT" and path == "/progress":
                return self.put_progress()
            raise ApiError(404, "Route inconnue.")
        except ApiError as e:
            self.send_json(e.code, {"error": e.msg})
        except Exception:
            self.send_json(500, {"error": "Erreur du serveur."})

    def register(self):
        check_rate(self.client_ip())
        pseudo, mdp = credentials(self.read_json())
        salt = secrets.token_bytes(16)
        try:
            cur_id = None
            with _db_lock:
                cur = _db.execute("INSERT INTO users(pseudo, salt, hash, created) VALUES (?,?,?,?)",
                                  (pseudo, salt, hash_mdp(mdp, salt), time.time()))
                _db.commit()
                cur_id = cur.lastrowid
        except sqlite3.IntegrityError:
            raise ApiError(409, "Ce pseudo est déjà pris.")
        self.send_json(201, {"token": new_session(cur_id), "pseudo": pseudo})

    def login(self):
        check_rate(self.client_ip())
        pseudo, mdp = credentials(self.read_json())
        row = sql("SELECT id, pseudo, salt, hash FROM users WHERE pseudo = ?", (pseudo,), one=True)
        if row is None:
            hash_mdp(mdp, b"0" * 16)  # même temps de réponse qu'un vrai compte
            raise ApiError(401, "Pseudo ou mot de passe incorrect.")
        if not hmac.compare_digest(hash_mdp(mdp, row[2]), row[3]):
            raise ApiError(401, "Pseudo ou mot de passe incorrect.")
        self.send_json(200, {"token": new_session(row[0]), "pseudo": row[1]})

    def logout(self):
        _, _, th = self.current_user()
        sql("DELETE FROM sessions WHERE token_hash = ?", (th,), commit=True)
        self.send_json(200, {"ok": True})

    def get_progress(self):
        uid, pseudo, _ = self.current_user()
        row = sql("SELECT data, updated FROM progress WHERE user_id = ?", (uid,), one=True)
        data = json.loads(row[0]) if row else {}
        self.send_json(200, {"pseudo": pseudo, "data": data, "updated": row[1] if row else 0})

    def put_progress(self):
        uid, _, _ = self.current_user()
        data = self.read_json().get("data")
        if not isinstance(data, dict) or len(data) > 50:
            raise ApiError(400, "Progression invalide.")
        for k, v in data.items():
            if not KEY_RE.match(k) or not isinstance(v, str):
                raise ApiError(400, "Progression invalide.")
        updated = time.time()
        sql("INSERT INTO progress(user_id, data, updated) VALUES (?,?,?) "
            "ON CONFLICT(user_id) DO UPDATE SET data = excluded.data, updated = excluded.updated",
            (uid, json.dumps(data, ensure_ascii=False), updated), commit=True)
        self.send_json(200, {"updated": updated})

    def do_GET(self):
        self.route("GET")

    def do_POST(self):
        self.route("POST")

    def do_PUT(self):
        self.route("PUT")


if __name__ == "__main__":
    print(f"revision-api : http://{HOST}:{PORT}  base : {DB_PATH}", flush=True)
    ThreadingHTTPServer((HOST, PORT), Handler).serve_forever()
