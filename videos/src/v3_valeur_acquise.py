from vid import *

m = Movie("valeur-acquise")
title_card(m, "La valeur acquise", "Savoir si l’on est en retard, et si l’on coûte trop cher")
header(m, "La valeur acquise", "Exemple : à mi-projet, en k€")

# 0. Règle 0/100
def r0(ctx, a, t):
    box(ctx, 190, 170, 900, 300, fill=MIST, stroke=LINE, a=a, r=20)
    text(ctx, "« Où en es-tu ? »  →  « À 90 % ! »", W / 2, 250, 34, INK, a, bold=True, align="center")
    text(ctx, "Règle 0/100", W / 2, 340, 30, GD, a, bold=True, align="center")
    text(ctx, "Une tâche vaut 0 % tant qu’elle n’est pas finie, 100 % ensuite.", W / 2, 395, 24, INK, a, align="center")
e0 = m.add(r0)
m.caption("Pour mesurer l’avancement, « où en es-tu ? » donne toujours « à 90 % ». On compte donc 0 % tant que ce n’est pas fini.")
m.hide(e0)
m.wait(0.6)

BX, SC = 500, 5.6
ROWS = [("VP", "Valeur planifiée", "Ce qu’on aurait dû produire à cette date", 100, SOFT),
        ("VA", "Valeur acquise", "Ce qu’on a vraiment produit, au budget prévu", 80, G),
        ("CR", "Coût réel", "Ce que ce travail a coûté", 110, RED)]
CAP = ["VP, la valeur planifiée : ce qu’on aurait dû avoir produit à cette date. Ici, 100 k€.",
       "VA, la valeur acquise : ce qu’on a réellement produit, valorisé au budget prévu. 80 k€.",
       "CR, le coût réel : ce que ce travail a vraiment coûté. 110 k€."]
for i, (k, n, d, v, col) in enumerate(ROWS):
    y = 110 + i * 82
    t0 = m.T

    def draw(ctx, a, t, y=y, k=k, n=n, d=d, v=v, col=col, t0=t0):
        text(ctx, k, 60, y + 36, 34, col, a, bold=True)
        text(ctx, n, 135, y + 24, 20, INK, a, bold=True)
        text(ctx, d, 135, y + 50, 15, SOFT, a)
        g = ease((t - t0 - 0.3) / 1.0)
        box(ctx, BX, y + 8, max(1, v * SC * g), 46, fill=col, stroke=None, a=a, r=8)
        text(ctx, f"{round(v * g)} k€", BX + v * SC * g + 12, y + 40, 22, INK, a, bold=True)
    e = m.add(draw)
    e.moving = lambda t, t0=t0: t0 + 0.3 <= t <= t0 + 1.4
    m.caption(CAP[i])

FY = 375
def formula(x, title, f1, f2, res, verdict, t0):
    def draw(ctx, a, t):
        box(ctx, x, FY, 540, 205, fill=WHITE, stroke=LINE, a=a)
        text(ctx, title, x + 28, FY + 38, 20, SOFT, a, bold=True)
        text(ctx, f1, x + 28, FY + 86, 32, INK, a, bold=True)
        text(ctx, f2, x + 28, FY + 126, 24, SOFT, a)
        ra = a * ease((t - t0 - 1.4) / FADE)
        text(ctx, res, x + 28, FY + 172, 30, RED, ra, bold=True)
        w = width(ctx, verdict, 18, True) + 24
        box(ctx, x + 512 - w, FY + 147, w, 34, fill=REDBG, stroke=RED, a=ra, lw=1.5, r=17)
        text(ctx, verdict, x + 512 - w / 2, FY + 170, 18, RED, ra, bold=True, align="center")
    e = m.add(draw)
    e.moving = lambda t: t0 + 1.4 <= t <= t0 + 1.4 + FADE

formula(60, "Délais", "IPD = VA / VP", "= 80 / 100", "IPD = 0,80", "en retard", m.T)
m.caption("Délais : IPD = VA / VP = 80 / 100 = 0,80. Inférieur à 1 : le projet est en retard.")
formula(680, "Coûts", "IPC = VA / CR", "= 80 / 110", "IPC = 0,73", "trop cher", m.T)
m.caption("Coûts : IPC = VA / CR = 80 / 110 = 0,73. Inférieur à 1 : il coûte plus cher que prévu.")

t0 = m.T
def tip(ctx, a, t):
    for x, f in ((88, "IPD = "), (708, "IPC = ")):
        dx = width(ctx, f, 32, True)
        box(ctx, x + dx - 6, FY + 54, width(ctx, "VA", 32, True) + 12, 44, fill=(1, 0.85, 0.1), stroke=None, a=a * 0.35, r=8)
m.add(tip, t0, t0 + 6.5, z=5)
m.caption("Astuce : VA est toujours au numérateur. On la compare au prévu (VP) pour le délai, au réel (CR) pour le coût.")
m.caption("Bilan : 80 % du travail prévu, pour 110 % du budget prévu. Le projet dérive sur les deux axes.")

end_card(m, ["Règle 0/100 : une tâche vaut 0 % tant qu’elle n’est pas finie.",
             "IPD = VA / VP : inférieur à 1 = en retard.",
             "IPC = VA / CR : inférieur à 1 = plus cher que prévu.",
             "VA est toujours au numérateur."])
main(m, "valeur-acquise")
