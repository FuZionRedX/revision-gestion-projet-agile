from vid import *

m = Movie("wsjf")
title_card(m, "Prioriser : MoSCoW puis WSJF", "Pourquoi le spike passe devant la fonctionnalité la plus utile")
header(m, "Prioriser le backlog", "Cas TriagePro")

# 1. MoSCoW
MOS = [("Must", "Sans ça, la livraison n’a pas de sens", "≤ 60 % de l’effort", G),
       ("Should", "Important, mais contournable", "", SOFT),
       ("Could", "Si le temps le permet", "", SOFT),
       ("Won’t", "Pas cette fois, écrit noir sur blanc", "La case la plus utile", SOFT)]
els = []
for i, (k, d, r, col) in enumerate(MOS):
    x = 60 + i * 295
    def draw(ctx, a, t, x=x, k=k, d=d, r=r, col=col):
        box(ctx, x, 150, 275, 250, fill=MIST if col == G else WHITE, stroke=col if col == G else LINE, a=a, lw=2.5)
        text(ctx, k, x + 24, 210, 38, col if col == G else INK, a, bold=True)
        para(ctx, d, x + 24, 262, 20, 230, INK, a)
        if r:
            text(ctx, r, x + 24, 375, 18, GD, a, bold=True)
    els.append(m.add(draw, m.T + i * 0.35))
m.caption("D’abord MoSCoW, pour trier grossièrement. Règle clé : les Must ne dépassent pas 60 % de l’effort.")
m.caption("Mais quand tout reste en Must, il faut départager. C’est le rôle du WSJF.")
for e in els:
    m.hide(e)
m.wait(0.6)

# 2. Tableau
S = [  # nom, valeur, criticité, risque, taille
    ("Suggestion de réponse type", 13, 2, 2, 21),
    ("Classification 3 catégories", 8, 5, 5, 8),
    ("Interface de correction", 8, 3, 3, 13),
    ("Baseline par règles", 5, 5, 8, 3),
    ("Spike de faisabilité données", 3, 8, 13, 3)]
COLS = ["Valeur", "Criticité", "Risque", "Coût du retard", "Taille", "WSJF"]
CX = [560, 660, 760, 880, 1010, 1120]     # centres des colonnes
TY, RH = 120, 70
def fr(x):
    return f"{math.floor(x * 10 + 0.5) / 10:.1f}".replace(".", ",")

t_cols = {}
def head(ctx, a, t):
    text(ctx, "Story", 70, TY + 30, 18, SOFT, a, bold=True)
    for c, x in zip(COLS, CX):
        ca = a * ease((t - t_cols.get(c, 0)) / FADE)
        if c == "Coût du retard":
            text(ctx, "Coût du", x, TY + 18, 16, SOFT, ca, bold=True, align="center")
            text(ctx, "retard", x, TY + 38, 16, SOFT, ca, bold=True, align="center")
        else:
            text(ctx, c, x, TY + 30, 18, SOFT, ca, bold=True, align="center")
    rgba(ctx, INK, a); ctx.set_line_width(1.5)
    ctx.move_to(60, TY + 50); ctx.line_to(1180, TY + 50); ctx.stroke()
eh = m.add(head)
eh.moving = lambda t: any(v <= t <= v + FADE for v in t_cols.values())

order = [0, 1, 2, 3, 4]
final = sorted(range(5), key=lambda i: -(sum(S[i][1:4]) / S[i][4]))
sort_t = [None]
hl = {}   # index -> (t0, t1, couleur)

def row(i):
    n, v, c, r, size = S[i]
    cod = v + c + r
    def draw(ctx, a, t):
        y0 = TY + 56 + order.index(i) * RH
        if sort_t[0] is not None:
            y1 = TY + 56 + final.index(i) * RH
            y0 = y0 + (y1 - y0) * ease((t - sort_t[0]) / 1.6)
        if i in hl:
            t0, t1, col = hl[i]
            ha = ease((t - t0) / FADE) * (1 - ease((t - t1) / FADE))
            if ha > 0:
                box(ctx, 60, y0 + 4, 1120, RH - 8, fill=col, stroke=None, a=a * ha, r=10)
        text(ctx, n, 70, y0 + 42, 20, INK, a, bold=True)
        vals = [v, c, r, cod, size, fr(cod / size)]
        for cname, x, val in zip(COLS, CX, vals):
            ca = a * ease((t - t_cols.get(cname, 1e9)) / FADE)
            if ca > 0:
                col = GD if cname in ("Coût du retard", "WSJF") else INK
                text(ctx, str(val), x, y0 + 42, 22 if cname == "WSJF" else 20, col, ca, bold=cname == "WSJF", align="center")
        rgba(ctx, LINE, a); ctx.set_line_width(1)
        ctx.move_to(60, y0 + RH); ctx.line_to(1180, y0 + RH); ctx.stroke()
    e = m.add(draw)
    e.moving = lambda t: (sort_t[0] is not None and sort_t[0] <= t <= sort_t[0] + 1.6) or any(
        v_ <= t <= v_ + FADE for v_ in t_cols.values()) or (i in hl and (hl[i][0] <= t <= hl[i][0] + FADE or hl[i][1] <= t <= hl[i][1] + FADE))

for i in range(5):
    m.T += 0.15
    row(i)
m.T -= 0.75
m.caption("Cinq Must de TriagePro, rangés ici par valeur métier : la suggestion de réponse type paraît la plus importante.")
for c in ("Valeur", "Criticité", "Risque"):
    t_cols[c] = m.T
    m.T += 0.3
m.T -= 0.9
m.caption("On note chaque story sur trois critères, en Fibonacci : la valeur, la criticité dans le temps, la réduction du risque.")
t_cols["Coût du retard"] = m.T + 0.4
m.caption("Coût du retard = valeur + criticité + réduction du risque. Le spike : 3 + 8 + 13 = 24.")
t_cols["Taille"] = m.T
m.caption("On ajoute la taille de chaque story, en points.")
t_cols["WSJF"] = m.T + 0.4
m.caption("WSJF = coût du retard / taille. Le spike : 24 / 3 = 8. La suggestion : 17 / 21 = 0,8.")
sort_t[0] = m.T + 0.3
m.caption("On trie par WSJF décroissant.", hold=3.2)
hl[0] = (m.T, m.T + 6.5, REDBG)
m.caption("La suggestion de réponse a la plus forte valeur métier… et passe en dernier : elle est énorme (21 points).")
hl[4] = (m.T, m.T + 7, (0.85, 0.96, 0.9))
m.caption("Le spike a la plus faible valeur, mais passe en premier : il coûte peu et lève beaucoup de risque.")
m.caption("Lever l’incertitude d’abord, construire ensuite.", hold=3.5)

end_card(m, ["MoSCoW trie : les Must ne dépassent pas 60 % de l’effort.",
             "WSJF = (valeur + criticité + réduction du risque) / taille.",
             "On trie par WSJF décroissant.",
             "Lever l’incertitude d’abord, construire ensuite."])
main(m, "wsjf")
