from vid import *

m = Movie("trois-points")
title_card(m, "L’estimation à trois points", "De O, M et P à « 7 jours, entre 3 et 11 »")
header(m, "L’estimation à trois points", "Exemple : entraîner et évaluer le premier modèle")

X0, X1, LY = 110, 1170, 300       # axe des jours : 0 → 16
def X(d): return X0 + (X1 - X0) * d / 16

# 1. Les trois valeurs
CARDS = [("O", "optimiste", "Tout se passe bien", 3), ("M", "le plus probable", "Le scénario le plus fréquent", 6),
         ("P", "pessimiste", "Les difficultés arrivent", 15)]
t0 = m.T
for i, (k, n, d, v) in enumerate(CARDS):
    x = 110 + i * 360
    def draw(ctx, a, t, x=x, k=k, n=n, d=d, v=v, tv=t0 + 4.2):
        box(ctx, x, 100, 330, 110, fill=MIST, stroke=LINE, a=a)
        text(ctx, k, x + 24, 160, 44, GD, a, bold=True)
        text(ctx, n, x + 78, 142, 22, INK, a, bold=True)
        text(ctx, d, x + 78, 172, 17, SOFT, a)
        va = a * ease((t - tv) / FADE)
        text(ctx, f"{v} j", x + 306, 196, 22, INK, va, bold=True, align="right")
    e = m.add(draw, t0 + i * 0.4)
    e.moving = lambda t, tv=t0 + 4.2: tv <= t <= tv + FADE
m.caption("Au lieu d’une seule durée, on en demande trois : optimiste, la plus probable, pessimiste.", hold=4.2)

def axis(ctx, a, t):
    rgba(ctx, INK, a); ctx.set_line_width(2)
    ctx.move_to(X0, LY); ctx.line_to(X1, LY); ctx.stroke()
    for d in range(0, 17):
        rgba(ctx, SOFT, a); ctx.move_to(X(d), LY - 6); ctx.line_to(X(d), LY + 6); ctx.stroke()
        if d % 2 == 0 or d in (3, 7, 11, 15):
            text(ctx, str(d), X(d), LY + 30, 16, SOFT, a, align="center")
    text(ctx, "jours", X1, LY + 54, 15, SOFT, a, align="right")
m.add(axis)

def marker(d, lab, col, y=LY, up=True):
    def draw(ctx, a, t):
        rgba(ctx, col, a); ctx.arc(X(d), y, 9, 0, 2 * math.pi); ctx.fill()
        text(ctx, lab, X(d), y - 22 if up else y + 66, 20, col, a, bold=True, align="center")
    return m.add(draw, z=3)

for i, (k, _, _, v) in enumerate(CARDS):
    m.T += 0.0
    marker(v, f"{k} = {v}", INK if k != "M" else GD).t_in = m.T + 0.3 * i
m.caption("Exemple du cours : O = 3 jours, M = 6 jours, P = 15 jours.")

# 2. Durée attendue
FY = 398
def fE(ctx, a, t, t2=[None]):
    box(ctx, 110, FY, 520, 180, fill=WHITE, stroke=LINE, a=a)
    text(ctx, "Durée attendue", 140, FY + 36, 20, SOFT, a, bold=True)
    text(ctx, "E = (O + 4M + P) / 6", 140, FY + 82, 32, INK, a, bold=True)
eE = m.add(fE)
m.caption("La durée attendue est une moyenne pondérée : M compte 4 fois, et on divise par 6 car 1 + 4 + 1 = 6.")
t1 = m.T
def fE2(ctx, a, t):
    text(ctx, "= (3 + 4 × 6 + 15) / 6 = 42 / 6", 140, FY + 122, 24, SOFT, a)
    text(ctx, "E = 7 jours", 140, FY + 160, 28, GD, a * ease((t - t1 - 1.2) / FADE), bold=True)
e = m.add(fE2); e.moving = lambda t: t1 + 1.2 <= t <= t1 + 1.2 + FADE
marker(7, "E = 7", G, up=False).t_in = t1 + 1.4
m.caption("On remplace : (3 + 4 × 6 + 15) / 6 = 42 / 6 = 7 jours.")

# 3. Écart-type
t2 = m.T
def fS(ctx, a, t):
    box(ctx, 650, FY, 520, 180, fill=WHITE, stroke=LINE, a=a)
    text(ctx, "Incertitude (écart-type)", 680, FY + 36, 20, SOFT, a, bold=True)
    text(ctx, "σ = (P − O) / 6", 680, FY + 82, 32, INK, a, bold=True)
    text(ctx, "= (15 − 3) / 6 = 12 / 6", 680, FY + 122, 24, SOFT, a)
    text(ctx, "σ = 2 jours", 680, FY + 160, 28, GD, a * ease((t - t2 - 1.2) / FADE), bold=True)
e = m.add(fS); e.moving = lambda t: t2 + 1.2 <= t <= t2 + 1.2 + FADE
m.caption("L’écart-type mesure l’incertitude : σ = (P − O) / 6 = (15 − 3) / 6 = 2 jours.")

# 4. Intervalle
def band(ctx, a, t):
    box(ctx, X(3), LY - 13, X(11) - X(3), 26, fill=G, stroke=None, a=0.25 * a, r=8)
    text(ctx, "E − 2σ = 3", X(3), LY - 60, 17, GD, a, bold=True, align="center")
    text(ctx, "E + 2σ = 11", X(11), LY - 60, 17, GD, a, bold=True, align="center")
    text(ctx, "≈ 95 % des cas", (X(3) + X(11)) / 2, LY - 60, 16, GD, a, bold=True, align="center")
m.add(band, z=1)
m.caption("On annonce E ± 2σ, qui couvre environ 95 % des cas : de 7 − 4 = 3 à 7 + 4 = 11 jours.")

# 5. Asymétrie
def asym(ctx, a, t):
    y = LY + 86
    for d1, d2, lab, col in ((3, 6, "3 j", SOFT), (6, 15, "9 j", RED)):
        rgba(ctx, col, a); ctx.set_line_width(3)
        ctx.move_to(X(d1) + 4, y); ctx.line_to(X(d2) - 4, y); ctx.stroke()
        for d in (d1, d2):
            ctx.move_to(X(d), y - 8); ctx.line_to(X(d), y + 8); ctx.stroke()
        text(ctx, lab, (X(d1) + X(d2)) / 2, y - 10, 18, col, a, bold=True, align="center")
ea = m.add(asym, z=4)
ea.t_out = m.T + 9.5
m.caption("Pourquoi E = 7 alors que M = 6 ? La marge vers le haut (9 jours) vaut trois fois celle vers le bas (3 jours) : E se décale vers le pessimiste.")
m.wait(0.2)

# 6. Annonce
def ann(ctx, a, t):
    box(ctx, 160, 230, 960, 120, fill=G, stroke=None, a=a, r=18)
    text(ctx, "« 7 jours, entre 3 et 11, avec 95 % de confiance »", W / 2, 302, 34, WHITE, a, bold=True, align="center")
m.add(ann, z=6)
m.caption("On n’annonce pas « une semaine », mais « 7 jours, entre 3 et 11, avec 95 % de confiance ».")

end_card(m, ["E = (O + 4M + P) / 6", "σ = (P − O) / 6, et on annonce E ± 2σ (≈ 95 %).",
             "Une estimation sans marge d’erreur n’est pas une estimation.",
             "En IA, on s’engage sur un effort borné, jamais sur un résultat de modèle."])
main(m, "trois-points")
