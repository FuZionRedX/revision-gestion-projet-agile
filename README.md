# Révisions — Gestion de projet et méthodes agiles

Supports de révision pour le cours « Gestion de projet et méthodes Agiles » (ECE Paris, Bachelor 3, enseignant Dotémin Konaté), modules 0-1 à 4. Le cas fil rouge est **TriagePro**, la pré-qualification automatique des tickets de support de Novaflow.

## Contenu

| Dossier / fichier | Ce que c'est |
| --- | --- |
| [`index.html`](index.html) | Site de révision interactif, en un seul fichier |
| [`fiche/fiche-revision.md`](fiche/fiche-revision.md) | Fiche de cours détaillée : chaque notion, la méthode pour chaque tableau, des exemples |
| [`pdf/`](pdf/) | Les supports de cours des 4 modules, ouverts depuis chaque notion à la bonne page |
| [`videos/`](videos/) | Les 5 vidéos explicatives (MP4) et leurs vignettes |
| [`compte.js`](compte.js) | Comptes : connexion et sauvegarde de la progression sur le serveur |
| [`api/`](api/) | Petite API des comptes (Python + SQLite) qui tourne sur le Raspberry Pi |
| [`tp/TriagePro_Backlog_Sprint1.pdf`](tp/TriagePro_Backlog_Sprint1.pdf) | Rendu du TP du module 4 : Product Backlog et sprint 1 |

## Le site de révision

Ouvre `index.html` dans un navigateur (double-clic), sans rien installer. Il contient cinq onglets :

- **Cours** : les notions des 4 modules, à déplier une par une ; chaque module se replie avec la flèche au bout de son titre, et chaque notion ouvre le support du prof à la bonne page.
- **Vidéos** : 5 vidéos commentées (voix de synthèse) et sous-titrées (PERT, estimation à trois points, valeur acquise, Stacey et Cynefin, MoSCoW et WSJF), reliées aux notions du cours.
- **Flashcards** : 86 cartes à retourner (clic ou barre d'espace), avec un tri « Je savais » / « À revoir ». Deux modes : **révision** (les cartes seules) et **cours** (la partie du cours qui explique la réponse s'affiche à côté, passage clé surligné).
- **Exercices** :
  - 6 calculs dont les chiffres changent à chaque essai : estimation à trois points, valeur acquise, capacité d'un sprint, criticité, WSJF, marges PERT ;
  - 36 QCM corrigés, avec un indice et une explication.
- **Tableaux à remplir** : réseau PERT, RACI (contrôle des 4 erreurs), registre des risques, estimation à trois points, WSJF, choix d'une approche, Cynefin, valeurs du Manifeste. Chaque case est corrigée en vert ou en rouge.
- **Aide-mémoire** : formules, sigles, confusions à éviter, méthode pour chaque tableau, phrases à retenir.

Chaque exercice a un bouton **Aide** qui rappelle la méthode sans donner la réponse. La progression est enregistrée dans le navigateur (localStorage) ; une solution affichée ne compte pas dans le score. Avec un compte (pseudo et mot de passe, bouton **Se connecter** en haut à droite), elle est aussi sauvegardée sur le serveur et se retrouve sur n'importe quel appareil.

## Programme couvert

- **Module 0-1, fondamentaux** : projet et contraintes, parties prenantes, RACI, WBS et dictionnaire, estimation, PERT et Gantt, valeur acquise, risques.
- **Module 2, approches prédictives** : cascade, cycle en V, référentiels, limites du prédictif, Stacey, Cynefin, choix de méthode.
- **Module 3, culture agile** : origines, Manifeste, 12 principes, Lean, empirisme, anti-patterns, Ball Point Game.
- **Module 4, Scrum** : responsabilités, artefacts, Definition of Done, événements, user stories, INVEST, spikes, points, vélocité, MoSCoW, WSJF, burndown.

## Auteurs

Olivier Bonneyrat et Tatiana Blisac.

## Ajouts récents
- **Module 5** (Kanban, XP, mise à l’échelle) : 6 notions de cours, support `pdf/module-5.pdf`, cartes dédiées.
- **Flashcards par paquets** : `cartes.js` contient une réserve (~1 770 cartes, 31 notions) ; quand toutes les cartes affichées sont sues, un nouveau paquet de 20 arrive. Sources dans `cartes-src/` (`build.py` régénère `cartes.js`).
- **Entraînement DS** : `qcm.js` (97 QCM, tous modules), `ds.js` (questions vrai/faux justifié, analyse, Scrum en situation) et générateurs de calculs (trois points, valeur acquise, capacité, loi de Little, PERT). Après validation : correction + cours surligné.
