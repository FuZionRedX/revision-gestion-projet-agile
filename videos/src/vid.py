"""Petit moteur d'animation : des éléments qui apparaissent (fondu), bougent, se surlignent,
dessinés avec cairo et envoyés à ffmpeg. 1280x720, 30 i/s."""
import math, subprocess, os
import cairocffi as cairo

W, H, FPS = 1280, 720, 30
FONT = "Inter"
G = (0/255, 168/255, 98/255)        # vert du site
GD = (0/255, 128/255, 75/255)
INK = (0.043, 0.043, 0.063)
SOFT = (0.29, 0.33, 0.31)
MIST = (0.918, 0.98, 0.949)
LINE = (0.835, 0.902, 0.863)
RED = (0.75, 0.15, 0.11)
REDBG = (0.99, 0.91, 0.90)
WHITE = (1, 1, 1)
YEL = (1.0, 0.95, 0.63)
FADE = 0.45

# ---------- voix off (Piper, voix française siwis) ----------
import re, hashlib, wave, warnings
VOICE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "voix")
_voice = None
LETTRES = {"A": "a", "B": "bé", "C": "cé", "D": "dé", "E": "eu", "F": "èf", "G": "jé", "H": "ache", "I": "i",
           "M": "èm", "O": "o", "P": "pé"}
MOTS = [("WSJF", "double vé èss ji èf"), ("MoSCoW", "mosscow"), ("DTO", "dé té o"), ("FTO", "èf té o"),
        ("DTA", "dé té a"), ("FTA", "èf té a"), ("IPD", "i pé dé"), ("IPC", "i pé cé"), ("VA", "vé a"),
        ("VP", "vé pé"), ("CR", "cé ère"), ("PERT", "perte"), ("POC", "pok"), ("LLM", "èl èl èm"), ("RH", "ère ache"),
        ("IA", "i a"), ("PO", "pé o"), ("ISO", "iso"), ("Stacey", "stécy"), ("Cynefin", "kanévine"),
        ("Sprint Goal", "sprinte gôle"), ("spike", "spaïk"), ("Spike", "spaïk"), ("baseline", "beïzlaïne"),
        ("Won’t", "ouonte"), ("Should", "choude"), ("Could", "coude"), ("Must", "meusste"), ("data warehouse", "data ouèr-haousse"),
        ("Core banking", "kor banking"), ("chatbot", "tchatte-botte"), ("Chatbot", "tchatte-botte"), ("k€", " mille euros"),
        ("Scrum", "scrome"), ("backlog", "baque-logue"), ("Fibonacci", "fibonatchi")]

def to_speech(t):
    t = t.replace("«", "").replace("»", "").replace("…", ".")
    for a, b in MOTS:
        t = re.sub(r"(?<![\w])" + re.escape(a) + r"(?![\w])", b, t)
    t = re.sub(r"(?<![\w])([A-I]) → (?=[A-I](?![\w]))", r"\1, ", t)
    t = re.sub(r"(?<![\w])([A-I]) → (?=[A-I](?![\w]))", r"\1, ", t)
    t = t.replace("→", ", puis,").replace("×", " fois ").replace(" − ", " moins ").replace("−", " moins ")
    t = t.replace("±", " plus ou moins ").replace("≈", " environ ").replace("σ", " sigma ").replace("%", " pour cent")
    t = re.sub(r"\s=\s", " égale ", t).replace(" + ", " plus ").replace(" / ", " divisé par ")
    t = t.replace("(", ", ").replace(")", ", ").replace(" h ", " heures ").replace(" min", " minutes")
    t = re.sub(r"(?<![\w’'])([A-IMOP])(?![\w’'])", lambda m: LETTRES[m.group(1)], t)
    return re.sub(r"\s+", " ", t).strip()

def say(text):
    """Synthétise la phrase (avec cache) ; renvoie (fichier wav, durée)."""
    global _voice
    os.makedirs("/tmp/tts", exist_ok=True)
    sp = to_speech(text)
    f = "/tmp/tts/" + hashlib.md5(sp.encode()).hexdigest() + ".wav"
    if not os.path.exists(f):
        if _voice is None:
            warnings.filterwarnings("ignore")
            from piper import PiperVoice
            _voice = PiperVoice.load(os.path.join(VOICE_DIR, "fr-siwis-medium.onnx"),
                                     config_path=os.path.join(VOICE_DIR, "fr-siwis-medium.onnx.json"))
        with wave.open(f + ".tmp", "wb") as w:
            _voice.synthesize_wav(sp, w)
        os.replace(f + ".tmp", f)
    with wave.open(f) as w:
        return f, w.getnframes() / w.getframerate()


def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


class El:
    """Élément : apparaît à t_in, disparaît à t_out (fondus). draw(ctx, a, t) dessine avec l'opacité a."""
    def __init__(self, draw, t_in=0, t_out=None, z=0):
        self.draw_fn, self.t_in, self.t_out, self.z = draw, t_in, t_out, z

    def alpha(self, t):
        a = ease((t - self.t_in) / FADE)
        if self.t_out is not None:
            a = min(a, 1 - ease((t - self.t_out) / FADE))
        return a

    def busy(self, t):
        if self.t_in <= t <= self.t_in + FADE:
            return True
        if self.t_out is not None and self.t_out <= t <= self.t_out + FADE:
            return True
        return getattr(self, "moving", lambda t: False)(t)


# ---------- primitives de dessin ----------
def rgba(ctx, c, a):
    ctx.set_source_rgba(c[0], c[1], c[2], a)


def font(ctx, size, bold=False, italic=False):
    ctx.select_font_face(FONT, cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)


def text(ctx, s, x, y, size=24, color=INK, a=1, bold=False, align="left", italic=False):
    font(ctx, size, bold, italic)
    e = ctx.text_extents(s)
    if align == "center":
        x -= e[4] / 2
    elif align == "right":
        x -= e[4]
    rgba(ctx, color, a)
    ctx.move_to(x, y)
    ctx.show_text(s)
    return e[4]


def width(ctx, s, size, bold=False):
    font(ctx, size, bold)
    return ctx.text_extents(s)[4]


def wrap(ctx, s, size, maxw, bold=False):
    words, lines, cur = s.split(" "), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if width(ctx, t, size, bold) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(ctx, s, x, y, size, maxw, color=INK, a=1, bold=False, lh=1.3, align="left"):
    for i, l in enumerate(wrap(ctx, s, size, maxw, bold)):
        text(ctx, l, x, y + i * size * lh, size, color, a, bold, align)


def rrect(ctx, x, y, w, h, r=12):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()


def box(ctx, x, y, w, h, fill=WHITE, stroke=LINE, a=1, lw=2, r=12):
    rrect(ctx, x, y, w, h, r)
    if fill:
        rgba(ctx, fill, a)
        ctx.fill_preserve()
    if stroke:
        rgba(ctx, stroke, a)
        ctx.set_line_width(lw)
        ctx.stroke()
    else:
        ctx.new_path()


def arrow(ctx, x1, y1, x2, y2, color=SOFT, a=1, lw=2.5, head=12):
    rgba(ctx, color, a)
    ctx.set_line_width(lw)
    ang = math.atan2(y2 - y1, x2 - x1)
    ctx.move_to(x1, y1)
    ctx.line_to(x2 - head * 0.8 * math.cos(ang), y2 - head * 0.8 * math.sin(ang))
    ctx.stroke()
    ctx.move_to(x2, y2)
    ctx.line_to(x2 - head * math.cos(ang - 0.42), y2 - head * math.sin(ang - 0.42))
    ctx.line_to(x2 - head * math.cos(ang + 0.42), y2 - head * math.sin(ang + 0.42))
    ctx.close_path()
    ctx.fill()


# ---------- montage ----------
class Movie:
    def __init__(self, title):
        self.els, self.T, self.title, self.audio = [], 0.0, title, []

    def add(self, draw, t_in=None, t_out=None, z=0):
        e = El(draw, self.T if t_in is None else t_in, t_out, z)
        self.els.append(e)
        return e

    def hide(self, e, t=None):
        e.t_out = self.T if t is None else t

    def caption(self, s, hold=None):
        """Sous-titre en bas d'écran ; la durée suit la longueur du texte."""
        dur = hold if hold is not None else max(3.0, len(s) / 15 + 1.6)
        t0 = self.T
        f, d = say(s)
        self.audio.append((t0 + 0.3, f))
        dur = max(dur, d + 1.0)

        def d(ctx, a, t):
            box(ctx, 60, 600, W - 120, 92, fill=INK, stroke=None, a=0.92 * a, r=16)
            ls = wrap(ctx, s, 24, W - 200)
            y0 = 654 - (len(ls) - 1) * 31 / 2
            for k, l in enumerate(ls):
                text(ctx, l, W / 2, y0 + k * 31, 24, WHITE, a, align="center")
        self.add(d, t0, t0 + dur - FADE * 0.5, z=10)
        self.T += dur
        return t0

    def wait(self, s):
        self.T += s

    def render(self, path):
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        ctx = cairo.Context(surf)
        ctx.set_antialias(cairo.ANTIALIAS_BEST)
        total = self.T + 0.6
        n = int(total * FPS)
        tmp = path[:-4] + ".part.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
                              "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                              "-crf", "24", "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
        last, els = None, sorted(self.els, key=lambda e: e.z)
        for i in range(n):
            t = i / FPS
            if last is None or any(e.busy(t) for e in els) or any(
                    abs(t - e.t_in - FADE) < 1 / FPS or (e.t_out is not None and abs(t - e.t_out - FADE) < 1 / FPS) for e in els):
                rgba(ctx, WHITE, 1)
                ctx.paint()
                for e in els:
                    a = e.alpha(t)
                    if a > 0.002:
                        e.draw_fn(ctx, a, t)
                surf.flush()
                last = bytes(surf.get_data())
            p.stdin.write(last)
        p.stdin.close()
        if p.wait() != 0:
            return total
        if self.audio:
            import numpy as np
            sr = 22050
            mix = np.zeros(int((total + 1) * sr), dtype=np.float32)
            for t0, f in self.audio:
                with wave.open(f) as w:
                    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
                i0 = int(t0 * sr)
                mix[i0:i0 + len(x)] += x[:len(mix) - i0]
            mix = mix[:int(total * sr)]
            mix *= 0.89 / max(1e-6, np.abs(mix).max())
            wav = path[:-4] + ".voix.wav"
            with wave.open(wav, "wb") as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
                w.writeframes((mix * 32767).astype(np.int16).tobytes())
            tmp2 = path[:-4] + ".av.mp4"
            r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-i", wav, "-map", "0:v", "-map", "1:a",
                                "-c:v", "copy", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", "-shortest", tmp2])
            os.remove(wav)
            if r.returncode == 0:
                os.remove(tmp); tmp = tmp2
        os.replace(tmp, path)
        return total


def header(m, title, sub=None):
    def d(ctx, a, t):
        rgba(ctx, G, a)
        ctx.rectangle(0, 0, W, 6)
        ctx.fill()
        text(ctx, title, 60, 58, 30, INK, a, bold=True)
        if sub:
            text(ctx, sub, W - 60, 58, 18, SOFT, a, align="right")
    m.add(d, 0)


def title_card(m, title, sub, dur=3.2):
    t0 = m.T
    f, d = say(title + ". " + sub + ".")
    m.audio.append((t0 + 0.4, f))
    dur = max(dur, d + 1.0)

    def d(ctx, a, t):
        rgba(ctx, G, a)
        ctx.paint()
        text(ctx, "Réviser la gestion de projet", W / 2, 250, 24, WHITE, a * 0.85, align="center")
        para(ctx, title, W / 2, 340, 58, W - 200, WHITE, a, bold=True, align="center", lh=1.15)
        text(ctx, sub, W / 2, 480, 26, WHITE, a * 0.92, align="center")
    m.add(d, t0, t0 + dur - FADE, z=20)
    m.T += dur


def end_card(m, lines, dur=None):
    dur = dur or max(5.0, sum(len(l) for l in lines) / 16 + 2)
    t0 = m.T
    f, d = say("À retenir. " + " ".join(l if l.endswith(".") else l + "." for l in lines))
    m.audio.append((t0 + 0.4, f))
    dur = max(dur, d + 1.5)

    def d(ctx, a, t):
        rgba(ctx, WHITE, a)
        ctx.paint()
        rgba(ctx, G, a)
        ctx.rectangle(0, 0, W, 6)
        ctx.fill()
        text(ctx, "À retenir", 100, 150, 40, GD, a, bold=True)
        y = 230
        for l in lines:
            rgba(ctx, G, a)
            ctx.arc(112, y - 9, 7, 0, 2 * math.pi)
            ctx.fill()
            ls = wrap(ctx, l, 30, W - 260)
            for k, s in enumerate(ls):
                text(ctx, s, 140, y + k * 40, 30, INK, a)
            y += 40 * len(ls) + 34
    m.add(d, t0, None, z=30)
    m.T += dur


def main(m, name):
    import sys
    if len(sys.argv) > 1:
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
        for a_ in sys.argv[1:]:
            t = float(a_); rgba(ctx, WHITE, 1); ctx.paint()
            for e in sorted(m.els, key=lambda e: e.z):
                a = e.alpha(t)
                if a > 0.002: e.draw_fn(ctx, a, t)
            surf.write_to_png(f"/tmp/{name}_{a_}.png")
        print("durée", round(m.T, 1))
    else:
        print(name, round(m.render(f"out/{name}.mp4"), 1), "s")
