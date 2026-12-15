"""Cartes de calcul générées (chiffres variés, toujours justes)."""
import random


def fr(x, d=2):
    s = f"{x:.{d}f}".rstrip("0").rstrip(".") if d else str(round(x))
    return s.replace(".", ",")


def g04(n):
    r, out = random.Random(4), []
    while len(out) < n:
        k = r.choice([1, 2, 3])
        if k == 1:
            p = r.choice([2, 3, 4, 5]); d = r.randint(2, 12); c = p * d
            out.append(f"Q Une charge de {c} jours-homme, faite par {p} personnes à temps plein, travail bien partageable : quelle durée ? || Environ {d} jours ({c} / {p}), si le travail se partage vraiment bien.")
        elif k == 2:
            h = r.choice([11, 16.5, 22, 27.5, 33, 44, 55, 66]); j = h / 5.5
            out.append(f"Q Avec 5,5 h productives par jour, combien de jours pour {fr(h,1)} heures de travail ? || {fr(j,1)} jours ({fr(h,1)} / 5,5).")
        else:
            a = r.choice([25, 50, 75]); d = r.choice([4, 8, 12, 20]); c = d * a / 100
            out.append(f"Q Une personne affectée à {a} % pendant {d} jours ouvrés fournit quelle charge ? || {fr(c,1)} jours-homme ({d} × {a} %).")
        out = list(dict.fromkeys(out))
    return out


def g05(n):
    r, out = random.Random(5), []
    while len(out) < n:
        o = r.randint(1, 8); p = o + 6 * r.randint(1, 4)
        ms = [m for m in range(o + 1, p) if (o + 4 * m + p) % 6 == 0]
        if not ms:
            continue
        m = r.choice(ms); e = (o + 4 * m + p) // 6; s = (p - o) // 6
        k = r.choice([1, 2, 3])
        if k == 1:
            out.append(f"Q O = {o}, M = {m}, P = {p} jours : durée attendue E ? || E = ({o} + 4 × {m} + {p}) / 6 = {o + 4*m + p} / 6 = {e} jours.")
        elif k == 2:
            out.append(f"Q O = {o}, M = {m}, P = {p} jours : écart-type σ ? || σ = ({p} − {o}) / 6 = {s} jour{'s' if s > 1 else ''}.")
        else:
            out.append(f"Q O = {o}, M = {m}, P = {p} jours : quel intervalle annoncer (95 %) ? || E = {e}, σ = {s} : « {e} jours, entre {e - 2*s} et {e + 2*s} ».")
        out = list(dict.fromkeys(out))
    return out


def g06(n):
    r, out = random.Random(6), []
    while len(out) < n:
        k = r.choice([1, 2, 3, 4, 5, 6])
        if k == 1:
            a = r.randint(0, 25); d = r.randint(2, 10)
            out.append(f"Q Une tâche a une DTO de {a} et dure {d} jours : quelle FTO ? || FTO = DTO + durée = {a + d}.")
        elif k == 2:
            f = r.randint(10, 40); d = r.randint(2, 9)
            out.append(f"Q Une tâche a une FTA de {f} et dure {d} jours : quelle DTA ? || DTA = FTA − durée = {f - d}.")
        elif k == 3:
            x, y = r.sample(range(5, 30), 2)
            out.append(f"Q Passe avant : deux prédécesseurs finissent au plus tôt à {x} et {y}. Quelle DTO ? || La plus tardive des FTO : {max(x, y)}.")
        elif k == 4:
            x, y = r.sample(range(5, 30), 2)
            out.append(f"Q Passe arrière : deux successeurs ont une DTA de {x} et {y}. Quelle FTA ? || La plus précoce des DTA : {min(x, y)}.")
        elif k == 5:
            a = r.randint(0, 20); m = r.choice([0, 0, 1, 2, 3, 5, 8])
            out.append(f"Q DTO = {a}, DTA = {a + m} : marge totale ? La tâche est-elle critique ? || Marge totale = DTA − DTO = {m}. {'Oui, elle est critique (marge nulle).' if m == 0 else 'Non, elle n’est pas critique.'}")
        else:
            f = r.randint(5, 25); g = f + r.randint(0, 6)
            out.append(f"Q Une tâche finit au plus tôt à {f} ; son successeur le plus précoce commence au plus tôt à {g}. Marge libre ? || Marge libre = {g} − {f} = {g - f}.")
        out = list(dict.fromkeys(out))
    return out


def g07(n):
    r, out = random.Random(7), []
    while len(out) < n:
        vp = r.choice([50, 80, 100, 120, 150, 200, 250]); va = vp * r.choice([0.6, 0.7, 0.75, 0.8, 0.9, 1.0, 1.1, 1.2])
        cr = va * r.choice([0.8, 0.9, 1.0, 1.1, 1.25])
        va, cr = round(va), round(cr)
        ipd, ipc = va / vp, va / cr
        k = r.choice([1, 2, 3])
        dl = "en retard" if ipd < 1 else ("à l’heure" if ipd == 1 else "en avance")
        co = "plus cher que prévu" if ipc < 1 else ("dans le budget" if ipc == 1 else "moins cher que prévu")
        if k == 1:
            out.append(f"Q VP = {vp} k€, VA = {va} k€ : IPD ? Que conclure ? || IPD = VA / VP = {va} / {vp} = {fr(ipd)} : le projet est {dl}.")
        elif k == 2:
            out.append(f"Q VA = {va} k€, CR = {cr} k€ : IPC ? Que conclure ? || IPC = VA / CR = {va} / {cr} = {fr(ipc)} : le projet coûte {co}.")
        else:
            out.append(f"Q VP = {vp}, VA = {va}, CR = {cr} (k€) : le projet est-il en retard ? trop cher ? || IPD = {fr(ipd)} ({dl}), IPC = {fr(ipc)} ({co}).")
        out = list(dict.fromkeys(out))
    return out


def g08(n):
    r, out = random.Random(8), []
    while len(out) < n:
        p, i = r.randint(1, 5), r.randint(1, 5); c = p * i
        z = "rouge, plan d’action immédiat" if c >= 15 else ("orange, plan de contingence et revue à chaque jalon" if c >= 6 else "vert, accepté et surveillé")
        out.append(f"Q Probabilité {p}, impact {i} : criticité et zone ? || Criticité = {p} × {i} = {c} : zone {z}.")
        out = list(dict.fromkeys(out))
    return out


def g24(n):
    r, out = random.Random(24), []
    while len(out) < n:
        k = r.choice([1, 2, 3, 4])
        if k == 1:
            v = r.choice([20, 24, 25, 28, 30, 32, 35, 40]); p = r.choice([3, 4, 5, 6]); j = 10 * p; dsp = j - r.randint(1, 8)
            cap = v * dsp / j
            out.append(f"Q Vélocité {v}, {p} personnes sur un sprint de 10 jours, {dsp} jours réellement disponibles : combien de points engager ? || {v} × {dsp} / {j} = {fr(cap,1)} → on engage {int(cap)} points (arrondi vers le bas).")
        elif k == 2:
            v = r.choice([20, 25, 30, 40, 50]); s = r.randint(2, 8); pts = v * s
            out.append(f"Q {pts} points restants, vélocité de {v} points par sprint de 2 semaines : combien de sprints et de semaines ? || {pts} / {v} = {s} sprints, soit {2*s} semaines.")
        elif k == 3:
            a, b, c = r.choice([1, 2, 3, 5, 8, 13]), r.choice([1, 2, 3, 5, 8, 13]), r.choice([1, 2, 3, 5, 8, 13]); t = r.choice([1, 2, 3, 5, 8, 13, 21])
            out.append(f"Q Valeur {a}, criticité {b}, réduction du risque {c}, taille {t} : WSJF ? || Coût du retard = {a + b + c} ; WSJF = {a + b + c} / {t} = {fr((a + b + c) / t, 1)}.")
        else:
            h = r.choice([60, 80, 100, 120, 150, 200])
            out.append(f"Q Sprint 1, sans historique, {h} heures réellement disponibles : combien d’heures remplir ? || 60 % : {fr(h * 0.6, 0)} heures ; le reste absorbe l’imprévu.")
        out = list(dict.fromkeys(out))
    return out


GEN = {4: g04, 5: g05, 6: g06, 7: g07, 8: g08, 24: g24}
