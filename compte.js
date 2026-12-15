/* Comptes du site de révision : un pseudo et un mot de passe pour sauvegarder la progression
   sur le serveur et la retrouver sur n'importe quel appareil.
   Sans compte, rien ne change : la progression reste dans le navigateur (localStorage).
   Ce fichier doit être chargé AVANT le script principal de index.html. */
(() => {
  const API = '/api';
  const AUTH = 'gpa-auth';   // { token, pseudo }
  const SYNC = 'gpa-sync';   // date de la dernière version serveur appliquée
  const ls = window.localStorage;
  const origSet = Storage.prototype.setItem;

  const isData = k => k.startsWith('gpa-') && k !== AUTH && k !== SYNC;
  const get = k => { try { return ls.getItem(k); } catch (e) { return null; } };
  const put = (k, v) => { try { origSet.call(ls, k, v); } catch (e) {} };
  const del = k => { try { ls.removeItem(k); } catch (e) {} };

  let auth = null;
  try { auth = JSON.parse(get(AUTH) || 'null'); } catch (e) {}

  // --- Progression locale --------------------------------------------------
  function collect() {
    const data = {};
    for (let i = 0; i < ls.length; i++) {
      const k = ls.key(i);
      if (k && isData(k)) data[k] = ls.getItem(k);
    }
    return data;
  }
  function apply(data) {
    Object.keys(collect()).forEach(del);
    for (const [k, v] of Object.entries(data || {})) if (isData(k)) put(k, v);
  }
  const same = (a, b) => JSON.stringify(Object.entries(a).sort()) === JSON.stringify(Object.entries(b).sort());

  // --- Appels à l'API -------------------------------------------------------
  async function api(method, path, body, keepalive) {
    const headers = { 'Content-Type': 'application/json' };
    if (auth) headers.Authorization = 'Bearer ' + auth.token;
    let res;
    try {
      res = await fetch(API + path, { method, headers, keepalive: !!keepalive,
        body: body ? JSON.stringify(body) : undefined });
    } catch (e) {
      return { ok: false, status: 0, json: { error: 'Serveur injoignable, vérifie ta connexion.' } };
    }
    let json = {};
    try { json = await res.json(); } catch (e) {}
    if (res.status === 401 && auth && path !== '/login') expired();
    return { ok: res.ok, status: res.status, json };
  }

  // --- Sauvegarde automatique ----------------------------------------------
  let timer = null, pending = false;
  function schedulePush() {
    if (!auth) return;
    pending = true;
    status('Sauvegarde…');
    clearTimeout(timer);
    timer = setTimeout(push, 1200);
  }
  async function push(keepalive) {
    if (!auth || !pending) return;
    pending = false;
    const r = await api('PUT', '/progress', { data: collect() }, keepalive);
    if (r.ok) { put(SYNC, String(r.json.updated)); status('Sauvegardé ✓'); }
    else if (auth) { pending = true; status('Non sauvegardé, nouvel essai…'); timer = setTimeout(push, 10000); }
  }
  // Chaque écriture de progression déclenche une sauvegarde
  Storage.prototype.setItem = function (k, v) {
    origSet.call(this, k, v);
    if (this === ls && isData(String(k))) schedulePush();
  };
  addEventListener('pagehide', () => { if (pending) { clearTimeout(timer); push(true); } });

  // Au chargement : récupérer la version du serveur si elle est plus récente
  async function pull() {
    if (!auth) return;
    const r = await api('GET', '/progress');
    if (!r.ok) { if (auth) status('Hors ligne'); return; }
    const local = collect();
    const last = Number(get(SYNC) || 0);
    if (r.json.updated > last && !same(r.json.data, local)) {
      apply(r.json.data);
      put(SYNC, String(r.json.updated));
      location.reload();
    } else if (!r.json.updated && Object.keys(local).length) {
      pending = true; push();
    } else {
      status('Sauvegardé ✓');
    }
  }

  // --- Connexion / déconnexion ---------------------------------------------
  async function connect(mode, pseudo, mdp) {
    const r = await api('POST', mode === 'register' ? '/register' : '/login', { pseudo, mdp });
    if (!r.ok) return r.json.error || 'Erreur ' + r.status;
    auth = { token: r.json.token, pseudo: r.json.pseudo };
    put(AUTH, JSON.stringify(auth));
    const p = await api('GET', '/progress');
    if (p.ok && p.json.updated) {
      apply(p.json.data);                       // le compte a déjà une progression : on la reprend
      put(SYNC, String(p.json.updated));
    } else {
      pending = true; await push();             // compte neuf : on y enregistre la progression actuelle
    }
    location.reload();
    return null;
  }
  async function logout() {
    if (pending) { clearTimeout(timer); await push(); }
    await api('POST', '/logout');
    forget();
  }
  function expired() {
    alert('Ta session a expiré, reconnecte-toi pour retrouver ta progression.');
    forget();
  }
  function forget() {
    auth = null;
    Object.keys(collect()).forEach(del);       // ordinateur partagé : on ne laisse rien
    del(AUTH); del(SYNC);
    location.reload();
  }

  // --- Interface -------------------------------------------------------------
  const css = `
.compte{display:flex;justify-content:flex-end;align-items:center;gap:10px;flex-wrap:wrap;padding-top:14px;margin-bottom:-10px;font-size:14px}
.compte button{min-height:36px;padding:4px 14px;background:transparent;color:#fff;border-color:rgba(255,255,255,.65);font-weight:600}
.compte .etat{opacity:.9}
dialog.compte-d{border:1.5px solid var(--line);border-radius:16px;background:var(--bg);color:var(--ink);padding:24px;width:min(380px,calc(100% - 32px))}
dialog.compte-d::backdrop{background:rgba(0,0,0,.45)}
.compte-d label{display:grid;gap:4px;margin:12px 0;font-weight:500}
.compte-d .note{color:var(--soft);font-size:14px;margin:0 0 4px}
.compte-d .row{margin-top:16px}`;
  const style = document.createElement('style');
  style.textContent = css;
  document.head.appendChild(style);

  const bar = document.createElement('div');
  bar.className = 'compte';
  bar.innerHTML = auth
    ? `<span>Connecté : <b></b></span><span class="etat" role="status"></span><button type="button" data-a="out">Se déconnecter</button>`
    : `<span class="etat">Progression enregistrée sur cet appareil</span><button type="button" data-a="in">Se connecter</button>`;
  if (auth) bar.querySelector('b').textContent = auth.pseudo;
  const etat = bar.querySelector('.etat');
  function status(t) { if (auth && etat) etat.textContent = '· ' + t; }

  const dlg = document.createElement('dialog');
  dlg.className = 'compte-d';
  dlg.innerHTML = `
<form method="dialog">
  <h3>Mon compte</h3>
  <p class="note">Un pseudo et un mot de passe suffisent : ta progression est sauvegardée et tu la retrouves sur n'importe quel appareil. N'utilise pas un mot de passe important.</p>
  <label>Pseudo<input name="pseudo" autocomplete="username" required minlength="3" maxlength="20" pattern="[A-Za-z0-9_.\\-]+" title="3 à 20 caractères : lettres, chiffres, point, tiret ou _"></label>
  <label>Mot de passe<input name="mdp" type="password" autocomplete="current-password" required minlength="4" maxlength="100"></label>
  <p class="msg bad" role="alert"></p>
  <div class="row">
    <button class="pri" value="login">Se connecter</button>
    <button value="register">Créer un compte</button>
    <button class="ghost" value="cancel" formnovalidate>Annuler</button>
  </div>
</form>`;
  const form = dlg.querySelector('form');
  const msg = dlg.querySelector('.msg');
  form.addEventListener('submit', async e => {
    const mode = e.submitter && e.submitter.value;
    if (mode === 'cancel') return;
    e.preventDefault();
    msg.textContent = mode === 'register' ? 'Création du compte…' : 'Connexion…';
    form.querySelectorAll('button').forEach(b => b.disabled = true);
    const err = await connect(mode, form.pseudo.value.trim(), form.mdp.value);
    form.querySelectorAll('button').forEach(b => b.disabled = false);
    if (err) msg.textContent = err;
  });

  bar.addEventListener('click', e => {
    const a = e.target.closest('button') && e.target.closest('button').dataset.a;
    if (a === 'in') { msg.textContent = ''; dlg.showModal(); form.pseudo.focus(); }
    if (a === 'out') logout();
  });

  const wrap = document.querySelector('header .wrap');
  if (wrap) wrap.prepend(bar);
  document.body.appendChild(dlg);
  pull();
})();
