from vid import *

m = Movie("pert")
title_card(m, "Le réseau PERT, pas à pas", "Passe avant, passe arrière, marges et chemin critique")
header(m, "Le réseau PERT de l’exercice", "Tôt : DTO → FTO   ·   Tard : DTA → FTA")

T = {  # durée, antécédents, DTO, FTO, DTA, FTA
    "A": (3, "", 0, 3, 0, 3), "B": (5, "A", 3, 8, 3, 8), "C": (4, "A", 3, 7, 4, 8),
    "D": (10, "BC", 8, 18, 8, 18), "E": (3, "B", 8, 11, 22, 25), "F": (6, "D", 18, 24, 18, 24),
    "G": (4, "EF", 24, 28, 25, 29), "H": (5, "F", 24, 29, 24, 29), "I": (3, "GH", 29, 32, 29, 32)}
POS = {"A": (110, 355), "B": (300, 245), "C": (300, 470), "D": (500, 355), "E": (630, 150),
       "F": (725, 355), "G": (925, 245), "H": (925, 470), "I": (1150, 355)}
CRIT = set("ABDFHI")
BW, BH = 150, 100
times = {k: {} for k in T}
focus = {k: [] for k in T}


def edge(p, q):
    """Point de sortie du rectangle centré en p, vers q."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    s = min(BW / 2 / abs(dx) if dx else 9e9, BH / 2 / abs(dy) if dy else 9e9)
    return p[0] + dx * s, p[1] + dy * s


def node(k):
    d, pre, dto, fto, dta, fta = T[k]
    x, y = POS[k]
    tm = times[k]

    def draw(ctx, a, t):
        fa = max([ease((t - f0) / FADE) * (1 - ease((t - f1) / FADE)) for f0, f1 in focus[k]] + [0])
        ca = ease((t - tm["crit"]) / FADE) if "crit" in tm else 0
        if fa > 0:
            box(ctx, x - BW / 2 - 8, y - BH / 2 - 8, BW + 16, BH + 16, fill=YEL, stroke=None, a=a * fa, r=16)
        box(ctx, x - BW / 2, y - BH / 2, BW, BH, fill=WHITE, stroke=LINE, a=a, lw=2)
        if ca:
            box(ctx, x - BW / 2, y - BH / 2, BW, BH, fill=REDBG, stroke=RED, a=a * ca, lw=4)
        text(ctx, f"{k} · {d} j", x, y - BH / 2 + 30, 22, INK, a, bold=True, align="center")
        if "early" in tm:
            ea = a * ease((t - tm["early"]) / FADE)
            text(ctx, "Tôt", x - 60, y + 8, 16, SOFT, ea)
            text(ctx, f"{dto} → {fto}", x + 60, y + 8, 19, GD, ea, bold=True, align="right")
        if "late" in tm:
            la = a * ease((t - tm["late"]) / FADE)
            text(ctx, "Tard", x - 60, y + 35, 16, SOFT, la)
            text(ctx, f"{dta} → {fta}", x + 60, y + 35, 19, INK, la, bold=True, align="right")
        if "mt" in tm:
            ma = a * ease((t - tm["mt"]) / FADE)
            mt = dta - dto
            lab = f"marge {mt}"
            w = width(ctx, lab, 15, True) + 16
            box(ctx, x - w / 2, y + BH / 2 - 2, w, 24, fill=(RED if mt == 0 else G), stroke=None, a=ma, r=12)
            text(ctx, lab, x, y + BH / 2 + 15, 15, WHITE, ma, bold=True, align="center")

    e = m.add(draw, z=2)
    e.moving = lambda t: any(v <= t <= v + FADE for v in tm.values()) or any(
        f0 <= t <= f0 + FADE or f1 <= t <= f1 + FADE for f0, f1 in focus[k])
    return e


crit_t = [None]


def link(a_, b_):
    p, q = POS[a_], POS[b_]
    (x1, y1), (x2, y2) = edge(p, q), edge(q, p)
    crit = a_ in CRIT and b_ in CRIT

    def draw(ctx, a, t):
        arrow(ctx, x1, y1, x2, y2, SOFT, a)
        if crit and crit_t[0] is not None:
            arrow(ctx, x1, y1, x2, y2, RED, a * ease((t - crit_t[0]) / FADE), lw=5, head=15)
    e = m.add(draw, z=1)
    e.moving = lambda t: crit and crit_t[0] is not None and crit_t[0] <= t <= crit_t[0] + FADE


# 1. Le réseau
t0 = m.T
for i, k in enumerate(T):
    m.T = t0 + i * 0.25
    node(k)
m.T = t0
m.caption("Neuf tâches, chacune avec sa durée en jours. On dessine une boîte par tâche…")
t0 = m.T
for i, (k, v) in enumerate(T.items()):
    for p in v[1]:
        m.T = t0 + i * 0.15
        link(p, k)
m.T = t0
m.caption("…et une flèche de chaque antécédent vers la tâche : D attend B et C, G attend E et F, I attend G et H.")


def early(k, t=None):
    times[k]["early"] = m.T if t is None else t


def late(k, t=None):
    times[k]["late"] = m.T if t is None else t


def foc(ks, dur):
    for k in ks:
        focus[k].append((m.T, m.T + dur))


# 2. Passe avant
early("A")
m.caption("Passe avant, de gauche à droite. A commence à 0 et finit à 3 : FTO = DTO + durée.")
early("B"); early("C")
m.caption("B et C suivent A : elles commencent à 3. B finit à 8, C à 7.")
foc("BCD", 6.2)
m.wait(0.3)
early("D", m.T + 1.6)
m.caption("D attend B (fin 8) et C (fin 7). On prend la plus tardive des fins : D commence à 8.")
early("E"); early("F", m.T + 0.4)
m.caption("E ne dépend que de B : 8 → 11. F suit D : 18 → 24.")
foc("EFG", 5.6)
early("G", m.T + 1.4); early("H", m.T + 1.8)
m.caption("G attend E (11) et F (24) : il commence à 24. H suit F : 24 → 29.")
foc("I", 6)
early("I", m.T + 0.8)
m.caption("I attend G (28) et H (29) : il commence à 29 et finit à 32. Le projet dure 32 jours.")

# 3. Passe arrière
late("I")
m.caption("Passe arrière, de droite à gauche. I doit finir à 32, donc commencer au plus tard à 29 : DTA = FTA − durée.")
late("G"); late("H", m.T + 0.3)
m.caption("G et H doivent finir avant le début de I, à 29. G : 25 → 29, H : 24 → 29.")
foc("FGH", 6.4)
late("F", m.T + 1.8)
m.caption("F a deux successeurs, G (début au plus tard 25) et H (24). On prend le plus précoce : F doit finir à 24.")
late("E"); late("D", m.T + 0.4)
m.caption("E doit finir avant G, à 25 : 22 → 25. D doit finir avant F : 8 → 18.")
foc("BDE", 6.0)
late("B", m.T + 1.6); late("C", m.T + 2.2); late("A", m.T + 2.8)
m.caption("B précède D (8) et E (22) : le plus précoce, 8. C : 4 → 8. A : 0 → 3.")

# 4. Marges
for i, k in enumerate(T):
    times[k]["mt"] = m.T + i * 0.15
foc("E", 6.5)
m.caption("Marge totale = début au plus tard − début au plus tôt. E peut glisser de 14 jours sans retarder le projet.")

# 5. Chemin critique
crit_t[0] = m.T
for k in CRIT:
    times[k]["crit"] = m.T
m.caption("Les tâches à marge nulle forment le chemin critique : A → B → D → F → H → I.")
m.caption("3 + 5 + 10 + 6 + 5 + 3 = 32 jours. C’est le seul endroit où accélérer raccourcit le projet.")
m.wait(0.5)

end_card(m, ["Passe avant : on prend la plus tardive des fins des prédécesseurs.",
             "Passe arrière : on prend le plus précoce des débuts des successeurs.",
             "Marge totale = DTA − DTO. Marge nulle = tâche critique.",
             "On calcule en PERT, on communique en Gantt."])

main(m, "pert")
