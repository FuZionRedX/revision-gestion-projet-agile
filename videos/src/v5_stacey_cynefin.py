from vid import *

m = Movie("stacey-cynefin")
title_card(m, "Stacey et Cynefin", "Choisir une approche selon l’incertitude du projet")
hd = m.add(lambda ctx, a, t: None)

def head(title, sub, t0, t1=None):
    def d(ctx, a, t):
        rgba(ctx, G, a); ctx.rectangle(0, 0, W, 6); ctx.fill()
        text(ctx, title, 60, 58, 30, INK, a, bold=True)
        text(ctx, sub, W - 60, 58, 18, SOFT, a, align="right")
    return m.add(d, t0, t1)

# ---------- Stacey ----------
X0, Y0, S = 140, 560, 440            # origine en bas à gauche, carré de 440 px
def P(u, v): return X0 + u * S, Y0 - v * S
h1 = head("La matrice de Stacey", "Le quoi × le comment", m.T)

ZONES = [(0, 0, "Simple", "Prédictif : cascade, V", (0.93, 0.97, 0.95)),
         (0, 0.5, "Complexe côté besoin", "Scrum", (0.88, 0.95, 0.91)),
         (0.5, 0, "Complexe côté technique", "Agile + spikes", (0.88, 0.95, 0.91)),
         (0.5, 0.5, "Chaotique", "Prototypes jetables", (0.99, 0.92, 0.9))]
zone_els = []
def axes(ctx, a, t):
    rgba(ctx, INK, a); ctx.set_line_width(2.5)
    ctx.move_to(X0, Y0 - S - 10); ctx.line_to(X0, Y0); ctx.line_to(X0 + S + 10, Y0); ctx.stroke()
    text(ctx, "Comment : certain  →  incertain (technique)", X0 + S / 2, Y0 + 30, 17, SOFT, a, align="center")
    ctx.save(); ctx.translate(X0 - 22, Y0 - S / 2); ctx.rotate(-math.pi / 2)
    text(ctx, "Quoi : accord  →  désaccord (besoin)", 0, 0, 17, SOFT, a, align="center"); ctx.restore()
e_ax = m.add(axes, z=2)
m.caption("Deux axes : l’accord sur ce qu’il faut faire (le besoin), et la certitude sur la façon de le faire (la technique).")
t0 = m.T
for i, (u, v, n, ap, col) in enumerate(ZONES):
    def d(ctx, a, t, u=u, v=v, n=n, ap=ap, col=col):
        x, y = P(u, v + 0.5)
        rgba(ctx, col, a); ctx.rectangle(x + 2, y + 2, S / 2 - 4, S / 2 - 4); ctx.fill()
        text(ctx, n, x + 12, y + 28, 15, INK, a, bold=True)
        text(ctx, ap, x + 12, y + 50, 15, GD, a, bold=True)
    zone_els.append(m.add(d, t0 + i * 0.5, z=1))
m.caption("Besoin et technique maîtrisés : prédictif. Besoin flou : Scrum. Technique incertaine : agile avec des spikes. Tout inconnu : prototypes jetables.")

PROJ = [("Core banking (date légale)", 0.12, 0.10, "Prédictif : le périmètre est fixé par un texte"),
        ("Site vitrine d’association", 0.22, 0.27, "Itératif léger : Scrum serait disproportionné"),
        ("Refonte data warehouse", 0.36, 0.30, "Hybride : architecture cadrée, incréments"),
        ("Freinage d’urgence (ISO 26262)", 0.86, 0.14, "Hybride imposé : V système, ML itératif"),
        ("POC détection de fraude", 0.70, 0.34, "Exploration bornée : time-box, critère d’arrêt"),
        ("Chatbot RH sur LLM", 0.86, 0.76, "Adaptatif strict : livrer étroit, mesurer")]
CAPS = ["Core banking : le régulateur fixe le périmètre et la date. Prédictif.",
        "Site vitrine pour une association, 2 personnes, 3 semaines : deux ou trois itérations de maquette suffisent.",
        "Refonte d’un data warehouse : architecture cadrée en amont, domaines livrés par incréments. Hybride.",
        "Freinage d’urgence : la norme impose le V au niveau système, mais le composant d’apprentissage itère. Hybride imposé.",
        "Détection de fraude : personne ne sait si le signal existe. Effort borné avec critère d’arrêt : un spike.",
        "Chatbot RH sur LLM : ni le besoin ni la technologie ne sont stables. Adaptatif strict."]
proj_els = []
for i, (n, u, v, ap) in enumerate(PROJ):
    def d(ctx, a, t, i=i, n=n, u=u, v=v, ap=ap):
        x, y = P(u, v)
        rgba(ctx, INK, a); ctx.arc(x, y, 15, 0, 2 * math.pi); ctx.fill()
        text(ctx, str(i + 1), x, y + 6, 17, WHITE, a, bold=True, align="center")
        ly = 120 + i * 76
        box(ctx, 680, ly, 540, 66, fill=WHITE, stroke=LINE, a=a, r=12)
        rgba(ctx, INK, a); ctx.arc(708, ly + 33, 15, 0, 2 * math.pi); ctx.fill()
        text(ctx, str(i + 1), 708, ly + 39, 17, WHITE, a, bold=True, align="center")
        text(ctx, n, 736, ly + 27, 18, INK, a, bold=True)
        text(ctx, ap, 736, ly + 52, 16, GD, a)
    proj_els.append(m.add(d, z=3))
    m.caption(CAPS[i])
m.caption("Un projet IA est complexe sur les deux axes : le métier ne sait pas ce qu’il veut avant d’avoir vu des résultats, et personne ne sait si les données suffisent.")
for e in [h1, e_ax] + zone_els + proj_els:
    m.hide(e)
m.wait(0.7)

# ---------- Cynefin ----------
head("Le framework Cynefin", "Comment agir selon le domaine", m.T)
DOM = [(120, 95, "Complexe", "Cause-effet visible après coup", "Expérimenter, observer, réagir", "Un modèle de prédiction métier"),
       (720, 95, "Compliqué", "Analysable par un expert", "Constater, analyser, appliquer", "Une architecture distribuée"),
       (120, 330, "Chaotique", "Aucune relation cause-effet", "Agir, observer, réagir", "Un incident de production majeur"),
       (720, 330, "Clair", "Évidente pour tous", "Constater, classer, appliquer", "Un serveur web standard")]
CC = ["Clair : la relation cause-effet est évidente. On constate, on classe, on applique la bonne pratique.",
      "Compliqué : un expert peut analyser le problème. On constate, on analyse, puis on applique.",
      "Complexe : on ne comprend qu’après coup. On expérimente, on observe, on réagit.",
      "Chaotique : aucune relation exploitable. On agit d’abord pour stabiliser, puis on observe.",
      "Confusion : on ne sait pas dans quel domaine on est. On découpe le problème."]
order = [3, 1, 0, 2]
dels = {}
for k, idx in enumerate(order):
    x, y, n, ce, act, ex = DOM[idx]
    def d(ctx, a, t, x=x, y=y, n=n, ce=ce, act=act, ex=ex):
        box(ctx, x, y, 440, 205, fill=MIST, stroke=LINE, a=a, r=16)
        text(ctx, n, x + 26, y + 46, 30, GD, a, bold=True)
        text(ctx, ce, x + 26, y + 84, 18, SOFT, a)
        text(ctx, act, x + 26, y + 130, 22, INK, a, bold=True)
        text(ctx, "Ex. : " + ex, x + 26, y + 176, 17, SOFT, a)
    dels[idx] = m.add(d)
    m.caption(CC[k])
def conf(ctx, a, t):
    box(ctx, 550, 250, 180, 125, fill=WHITE, stroke=INK, a=a, lw=2.5, r=16)
    text(ctx, "Confusion", 640, 292, 24, INK, a, bold=True, align="center")
    text(ctx, "Découper", 640, 324, 17, SOFT, a, align="center")
    text(ctx, "le problème", 640, 346, 17, SOFT, a, align="center")
m.add(conf, z=4)
m.caption(CC[4])
t0 = m.T
def key(ctx, a, t):
    for idx in (0, 1):
        x, y = DOM[idx][0], DOM[idx][1]
        box(ctx, x - 4, y - 4, 448, 213, fill=None, stroke=RED, a=a, lw=4, r=18)
m.add(key, t0, None, z=5)
m.caption("Compliqué n’est pas complexe : un problème compliqué a une bonne réponse, qu’un expert peut trouver.")
m.caption("Un problème complexe n’en a pas : on tente, on mesure, on ajuste. C’est le terrain de l’agilité.")

end_card(m, ["Stacey : accord sur le quoi × certitude sur le comment.",
             "Compliqué a une bonne réponse, complexe n’en a pas.",
             "Un projet IA est complexe sur les deux axes.",
             "L’hybride est le cas majoritaire : on choisit partie par partie."])
main(m, "stacey-cynefin")
