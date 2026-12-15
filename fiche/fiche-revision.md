# Fiche de révision — Gestion de projet et méthodes agiles

Cette fiche couvre les modules 0-1, 2, 3 et 4 du cours de Dotémin Konaté, avec pour chaque notion ce qu'elle veut dire, comment construire le tableau associé et un exemple tiré du cas TriagePro.

## 1. Vue d'ensemble

Le cours suit une seule question : comment mener un projet quand on ne sait pas tout à l'avance ? Chaque module ajoute un outil, et tous s'appliquent au même cas, TriagePro.

| Module | Question traitée | Outils à savoir faire |
| --- | --- | --- |
| 0-1 Fondamentaux | Comment cadrer, découper, estimer, planifier et sécuriser un projet ? | Matrice pouvoir/intérêt, RACI, WBS et dictionnaire, estimation à trois points, réseau PERT, Gantt, valeur acquise, registre des risques |
| 2 Approches prédictives | Quand le prédictif reste-t-il le bon choix, et comment choisir sa méthode ? | Cascade, cycle en V, matrice de Stacey, Cynefin, grille de décision |
| 3 Culture agile | D'où vient l'agilité et pourquoi fonctionne-t-elle ? | Manifeste, 12 principes, gaspillages Lean, empirisme, anti-patterns |
| 4 Scrum | Comment Scrum s'organise-t-il concrètement ? | Responsabilités, artefacts, événements, user stories, INVEST, planning poker, vélocité, MoSCoW, WSJF, burndown |

### Le cas fil rouge : TriagePro

Novaflow, éditeur SaaS de gestion documentaire (180 salariés, 4 000 clients), veut un outil qui pré-qualifie automatiquement les tickets du support.

- **Situation :** 800 tickets par jour, 22 agents sur 3 fuseaux horaires. Le tri manuel occupe 3 personnes à temps plein, crée 47 min de délai moyen et 18 % de mauvaises affectations.
- **Demande :** proposer une catégorie (8 valeurs) et une urgence (3 niveaux), et suggérer une réponse type quand un cas semblable a déjà été traité.
- **Objectif annoncé à la direction :** diviser par deux le délai de prise en charge d'ici la fin de l'exercice.
- **Moyens :** 600 000 tickets sur 3 ans, dont seulement 30 % bien étiquetés et qui contiennent des données personnelles. Équipe : 1 data scientist, 1 développeur back-end, le chef de projet. Deux agents seniors disponibles 4 h par semaine. Budget : 90 jours-homme sur 5 mois.
- **Contexte humain :** la responsable du support est enthousiaste, le DPO n'a pas été consulté, et deux agents seniors redoutent « une machine qui déciderait à leur place ».

### L'idée centrale du cours

Prédictif et agile ne s'opposent pas sur le sérieux, mais sur **ce qu'on décide de fixer** :

|  | Approche prédictive | Approche adaptative (agile) |
| --- | --- | --- |
| Ce qui est fixé | Le périmètre | Le délai et le coût |
| Ce qui s'ajuste | Le délai et le coût | Le périmètre |
| Ce qu'on sait | Ce qu'on livrera, pas exactement quand ni à quel prix | Quand on livrera, pas exactement quoi |

Conséquence à retenir : **un sprint ne s'allonge jamais, c'est son contenu qui se réduit.**

## 2. Le projet et ses contraintes (module 0-1)

Un projet est **une entreprise temporaire qui vise à créer un résultat unique**. Les deux mots qui comptent : *temporaire* (il a une fin) et *unique* (on ne l'a jamais produit à l'identique).

### Pourquoi les projets échouent

Environ un projet informatique sur trois atteint son objectif initial. La moitié dérive fortement en coût, en délai ou en périmètre, et le reste est abandonné. La cause est presque jamais technique (CHAOS Report : les chiffres exacts se discutent, la tendance est stable depuis 30 ans).

| Cause d'échec | Ce qu'on voit concrètement | Outil du cours qui y répond |
| --- | --- | --- |
| Besoin mal compris ou mouvant | Le produit livré n'est pas celui que le client attendait | Note de cadrage, agilité, user stories |
| Commanditaire absent | Les décisions sont repoussées, les arbitrages jamais tranchés | Parties prenantes, RACI |
| Charge sous-estimée | Délai dépassé de 50 à 200 % | Estimation à trois points, vélocité |
| Communication défaillante | Deux équipes développent la même chose différemment | RACI, Daily Scrum |
| Périmètre qui enfle sans arbitrage | Chaque demande est acceptée sans contrepartie | Triangle des contraintes, ligne « hors périmètre » |
| Risques non anticipés | Une dépendance externe bloque le projet 3 semaines | Registre des risques |
| Qualité sacrifiée sous pression | Une dette technique empêche toute évolution | Excellence technique, Definition of Done |

Pourquoi ça concerne tout le monde, même sans être chef de projet :

- **Savoir estimer et défendre son estimation :** annoncer « deux jours » sans savoir ce qu'ils recouvrent, c'est perdre la main sur son propre travail.
- **Savoir dire non avec une alternative :** « Je peux le faire, mais telle fonctionnalité sort du sprint » est une réponse professionnelle. Dire « oui » puis livrer en retard est une faute.
- **Rendre l'incertitude visible :** en IA, personne ne peut garantir 92 % de F1. Le rôle de l'ingénieur est de transformer cette incertitude en décision, pas de la cacher.

### Projet ou opérations ?

| Critère | Projet | Opérations |
| --- | --- | --- |
| Durée | Début et fin définis | Continu |
| Résultat | Unique, jamais produit à l'identique | Répétitif, standardisé |
| Équipe | Constituée puis dissoute | Permanente |
| Objectif | Atteindre un but puis s'arrêter | Maintenir un service |
| Exemple IT | Migrer le SI vers le cloud | Exploiter le SI au quotidien |
| Exemple IA | Construire un moteur de recommandation | Réentraîner et superviser ce moteur |

Astuce pour un exercice : demande-toi « est-ce que ça s'arrête quand c'est fini ? ». Si oui, c'est un projet.

### Le cycle de vie

Tout projet passe par quatre temps : **Initialisation** (l'opportunité vaut-elle un projet ?), **Planification** (comment on s'y prend), **Exécution** (on réalise et on contrôle), **Clôture** (on livre et on tire le bilan). Toutes les méthodes ont ces quatre temps ; ce qui change, c'est la taille du cycle : une seule fois pour tout le projet en cascade, toutes les deux semaines en Scrum.

### Le triangle des contraintes

On ne peut pas optimiser en même temps le **périmètre**, le **délai** et le **coût** à qualité constante. On en fixe deux, le troisième s'ajuste.

- **Périmètre (ce que le projet produit) :** l'augmenter sans contrepartie, c'est la définition du *scope creep*.
- **Délai (la date de livraison) :** le comprimer coûte plus cher que proportionnellement.
- **Coût (budget et ressources) :** ajouter des personnes ne divise pas la durée (loi de Brooks, partie 4).
- Les référentiels récents comptent **six contraintes** en ajoutant qualité, ressources et risque. L'idée ne change pas : toute variable ajoutée oblige une autre à céder.

### Les trois niveaux de succès

| Niveau | Question | Exemple d'échec |
| --- | --- | --- |
| 1. Gestion de projet | Livré dans les délais, le budget et le périmètre ? | Livré avec 2 mois de retard |
| 2. Produit | Le livrable fonctionne-t-il, est-il utilisé et apprécié ? | Les agents ignorent les suggestions |
| 3. Business | Le produit crée-t-il la valeur attendue ? | Le délai de prise en charge ne baisse pas |

Un projet peut réussir au niveau 1 et échouer au niveau 3 : livré à l'heure, jamais utilisé. **En IA, c'est le scénario le plus fréquent.** Dans une note de cadrage, on donne un indicateur par niveau.

## 3. Les parties prenantes (module 0-1)

Une partie prenante est toute personne ou tout groupe qui décide, réalise, utilise ou contraint le projet. **Une partie prenante oubliée se manifeste toujours, et toujours trop tard.**

### Étape 1 : les identifier avec les quatre cercles

On ne se fie pas à l'intuition : on balaie systématiquement quatre cercles.

| Cercle | Qui on y cherche | Exemple TriagePro |
| --- | --- | --- |
| Décision | Commanditaire, direction, comité de pilotage, financeur | La direction de Novaflow |
| Réalisation | Équipe projet, architectes, exploitation, sous-traitants | Data scientist, développeur, chef de projet |
| Usage | Utilisateurs finaux, support, formateurs, administrateurs | Agents de niveau 1, agents seniors, responsable du support |
| Contrainte | Juridique, RSSI, DPO, achats, régulateur, auditeurs | Le DPO (données personnelles dans les tickets) |

**En projet IA, le cercle Contrainte est celui qu'on oublie et celui qui coûte le plus cher** : sur TriagePro, un DPO non consulté peut arrêter le projet pour non-conformité RGPD.

### Étape 2 : les positionner sur la matrice pouvoir / intérêt

Pour chaque partie prenante, on se pose deux questions : peut-elle influencer ou bloquer le projet (**pouvoir**) ? Est-elle concernée par son résultat (**intérêt**) ? La case obtenue donne la stratégie.

*Diagram: Plus une partie prenante a de pouvoir et d’intérêt, plus on l’implique (matrice pouvoir / intérêt · 4 stratégies)*

| | Intérêt faible | Intérêt fort |
| --- | --- | --- |
| **Pouvoir fort** | **Satisfaire** : informer sans surcharger, jamais de surprise (ex. : le DPO) | **Gérer de près** : impliquer dans les décisions (ex. : la direction) |
| **Pouvoir faible** | **Surveiller** : veille, effort minimal (ex. : le fournisseur de l'outil) | **Tenir informé** : consulter, bons relais (ex. : les agents seniors) |

La case en haut à droite est celle des acteurs qui peuvent bloquer le projet et qui s'en soucient : ce sont eux qu'on implique le plus.

Comment construire le tableau dans un rendu :

1. Lister toutes les parties prenantes trouvées avec les quatre cercles (le TD en demande au moins dix).
2. Noter pour chacune un pouvoir (fort ou faible) et un intérêt (fort ou faible), avec une phrase de justification.
3. En déduire le quadrant et donc la stratégie.
4. Ajouter un **canal** concret par partie prenante : comité mensuel, mail hebdomadaire, atelier, démo de fin de sprint…
5. Préciser que la matrice **se révise à chaque jalon** : un acteur peut changer de case.

| Partie prenante | Pouvoir | Intérêt | Stratégie | Canal |
| --- | --- | --- | --- | --- |
| Direction (commanditaire) | Fort | Fort | Gérer de près | Comité de pilotage à chaque jalon |
| DPO | Fort | Faible au départ | Satisfaire | Avis formel avant toute utilisation des données |
| Agents seniors | Faible | Fort | Tenir informé | Ateliers d'annotation, démos |
| Fournisseur de l'outil de ticketing | Faible | Faible | Surveiller | Point technique si besoin |

### Étape 3 : répartir les responsabilités avec la matrice RACI

La RACI répond à une seule question : **qui fait quoi sur chaque activité ?** Une ligne par activité, une colonne par acteur, une lettre par case.

| Lettre | Nom | Signification | Règle |
| --- | --- | --- | --- |
| R | Responsible | Exécute la tâche | Peut être plusieurs personnes |
| A | Accountable | Tranche et valide | **Un seul et unique par ligne** |
| C | Consulted | Donne son avis avant la décision | Échange dans les deux sens |
| I | Informed | Reçoit l'information après coup | Sens unique |

Comment la remplir, ligne par ligne :

1. Mettre en lignes les activités du projet (le TD en demande dix), en colonnes les acteurs.
2. Pour chaque ligne, se demander d'abord **qui tranche** : c'est le A, une seule personne.
3. Puis **qui fait le travail** : le ou les R. Une même personne peut être A et R (noté A/R).
4. Puis **qui doit donner son avis avant** : les C. Puis **qui doit être prévenu après** : les I.
5. Laisser vide une case où l'acteur n'a aucun rôle.
6. Contrôler la matrice contre les quatre erreurs ci-dessous et l'écrire dans le rendu.

| Erreur dans la matrice | Ce qu'elle révèle |
| --- | --- |
| Deux A sur une ligne | Personne ne tranchera : le conflit est programmé |
| Aucun A sur une ligne | L'activité n'avancera pas |
| Une colonne remplie de R | Une personne surchargée, point de rupture du projet |
| Une colonne de I uniquement | Cette partie prenante a-t-elle vraiment sa place dans la matrice ? |

Exemple du cours (TriagePro) :

| Activité | Chef de projet | Data scientist | DPO | Resp. support | Direction |
| --- | --- | --- | --- | --- | --- |
| Cadrer le besoin | A | C | C | R | I |
| Qualifier le jeu de données | I | R | A | C | I |
| Choisir l'architecture du modèle | I | A/R | I | I | I |
| Valider la mise en production | R | C | C | C | A |
| Former les agents support | C | I | I | A/R | I |

Lecture : une seule lettre A par ligne, et personne n'a une colonne pleine de R.

## 4. Découper : la WBS (module 0-1)

La WBS (*Work Breakdown Structure*, ou organigramme des tâches) répond à une seule question : **que faut-il produire ?** Pas qui, pas quand, pas comment. Qui = RACI, quand = PERT et Gantt, comment = l'équipe.

### Les quatre règles de construction

| Règle | Ce qu'elle impose | Comment la vérifier |
| --- | --- | --- |
| 1. Règle des 100 % | Le niveau N+1 représente exactement 100 % du travail du niveau N : ni oubli, ni tâche inventée | Additionner les sous-lots : on doit retrouver tout le lot parent, et rien de plus |
| 2. Des livrables | Un lot est un nom, jamais un verbe : « Jeu de données annoté », pas « Annoter les données » | Chaque intitulé doit désigner une chose qu'on peut montrer |
| 3. Exclusivité | Deux lots ne se recouvrent jamais ; un travail appartient à un seul lot | Aucun travail ne doit pouvoir être rangé dans deux lots |
| 4. Règle des 8/80 | Un lot du dernier niveau pèse entre 8 et 80 heures | Sous 8 h on micro-gère, au-dessus de 80 h on ne sait plus ce qu'il contient |

### Comment construire la WBS, pas à pas

1. **Niveau 0 :** le nom du projet (0. TriagePro).
2. **Niveau 1 :** les grands blocs de livrables, numérotés 1, 2, 3… Un bon réflexe : penser aux phases du produit.
3. **Niveau 2 :** découper chaque bloc en livrables (1.1, 1.2…), en vérifiant la règle des 100 %.
4. **Niveau 3 :** descendre jusqu'à des lots de 8 à 80 heures (2.2.1, 2.2.2…). Le TD demande trois niveaux.
5. Vérifier les quatre règles, lot par lot.

WBS de TriagePro, niveaux 1 et 2 :

| Niveau 1 | Livrables de niveau 2 |
| --- | --- |
| 1. Cadrage | Besoin formalisé, étude de faisabilité |
| 2. Données | Corpus extrait, référentiel d'annotation |
| 3. Modèle | Classifieur entraîné, rapport d'évaluation |
| 4. Intégration | API de scoring, connecteur ticketing |
| 5. Changement | Agents formés, procédure de recours |

Sous le lot 2.2, le niveau 3 contiendrait : guide d'annotation rédigé, échantillon de 500 tickets doublement annoté, mesure d'accord inter-annotateurs. Le lot « Changement » est souvent oublié, alors que c'est lui qui assure le succès de niveau 2 (le produit est utilisé).

### Le dictionnaire de WBS

C'est une fiche par lot qui décrit précisément ce qu'il contient. On la remplit avec ces six champs (le TD en demande trois, dont celle du lot le plus risqué) :

| Champ | Ce qu'on y écrit | Exemple : lot 2.2 Référentiel d'annotation |
| --- | --- | --- |
| Description | Ce que contient le livrable | Guide définissant les 8 catégories et les 3 niveaux d'urgence, avec exemples et cas limites |
| Critère d'acceptation | Comment on sait qu'il est terminé, de façon mesurable | Accord inter-annotateurs (kappa de Cohen) supérieur à 0,75 sur l'échantillon de contrôle |
| Charge estimée | Quantité de travail | 24 heures |
| Responsable | Une personne | Data scientist |
| Prédécesseurs | Ce qui doit être fini avant | Lot 2.1, corpus historique extrait |
| Hors périmètre | Ce que le lot ne fera pas | L'annotation du corpus complet, traitée en 2.3 |

**La ligne « hors périmètre » est celle qui sauve les projets** : écrire ce qu'on ne fera pas est aussi important qu'écrire ce qu'on fera.

### Livrable ou jalon ?

|  | Livrable | Jalon |
| --- | --- | --- |
| Définition | Un produit du projet : document, composant, modèle entraîné | Un événement de durée nulle qui marque une décision ou une validation |
| Durée | A une durée de production | Durée zéro |
| Exemples | Rapport d'évaluation, API de scoring | Faisabilité validée, recette prononcée, mise en production |

Un bon jalon est **binaire** : il est atteint ou non. « Développement bien avancé » n'est pas un jalon.

### Charge, durée, délai

| Notion | Définition | Unité |
| --- | --- | --- |
| Charge | Quantité de travail | Jours-homme |
| Durée | Temps nécessaire pour effectuer ce travail | Jours ouvrés |
| Délai | Temps calendaire disponible | Date ou nombre de jours calendaires |

Exemple : une charge de 10 jours-homme faite par 2 personnes à temps plein donne une durée d'environ 5 jours, mais seulement si le travail se partage bien.

- **Loi de Brooks :** ajouter des personnes à un projet en retard le retarde davantage, car le coût de coordination croît plus vite que la capacité ajoutée.
- **Taux d'affectation :** un développeur n'est pas productif 7 h par jour sur son projet. Compter 5 à 6 h. Un projet planifié à 100 % est déjà en retard.

## 5. Estimer (module 0-1)

**Toute estimation est fausse.** Le but n'est pas d'avoir juste, c'est de connaître sa marge d'erreur et de la communiquer. Une estimation sans marge d'erreur n'est pas une estimation.

### Les quatre méthodes

| Méthode | Principe | Quand l'utiliser | Précision |
| --- | --- | --- | --- |
| Jugement d'expert | On demande à quelqu'un qui l'a déjà fait | Toujours, en complément des autres | Variable |
| Analogie | On compare à un projet passé similaire | En amont, quand on a peu d'informations | ± 50 % |
| Paramétrique | On applique un ratio connu (ex. : 1 min d'annotation par ticket × 500 tickets) | Domaine maîtrisé, historique disponible | ± 25 % |
| Bottom-up | On estime chaque lot de la WBS puis on additionne | Après un découpage détaillé | ± 10 à 15 % |

Plus on avance dans le découpage, plus on peut utiliser une méthode précise.

### L'estimation à trois points (PERT)

Au lieu d'une seule durée, on en donne trois :

- **O (optimiste) :** tout se passe bien ; il y a environ 10 % de chances de faire mieux.
- **M (le plus probable) :** le scénario le plus fréquent si on refaisait la tâche plusieurs fois.
- **P (pessimiste) :** les difficultés prévisibles sont arrivées, mais pas la catastrophe.

Deux formules à connaître par cœur :

```latex
E = \frac{O + 4M + P}{6} \qquad \sigma = \frac{P - O}{6}
```

- **E (durée attendue) :** une moyenne pondérée. M pèse 4 fois ; on divise par 6 parce que 1 + 4 + 1 = 6. E reste proche de M mais se décale vers l'extrême le plus éloigné (c'est la moyenne d'une loi Beta, méthode PERT de 1958).
- **σ (écart-type) :** mesure l'incertitude. L'écart entre O et P couvre environ 6 écarts-types, d'où la division par 6.
- **Intervalle annoncé :** E ± 2σ couvre environ 95 % des cas.

Méthode pas à pas, avec l'exemple du cours (« entraîner et évaluer le premier modèle ») :

1. Demander O, M et P : O = 3 j, M = 6 j, P = 15 j.
2. Calculer E = (3 + 4 × 6 + 15) / 6 = 42 / 6 = **7 jours**.
3. Calculer σ = (15 − 3) / 6 = **2 jours**.
4. Calculer l'intervalle : 7 − 2 × 2 = 3 et 7 + 2 × 2 = 11.
5. Annoncer : **« 7 jours, entre 3 et 11, avec 95 % de confiance »**, et pas « une semaine ».

Remarque : M = 6 mais E = 7, car la marge vers le haut (15 − 6 = 9 j) vaut trois fois la marge vers le bas (6 − 3 = 3 j). Le TD demande ce tableau sur huit lots, avec les colonnes O, M, P, E et σ, puis la charge totale et l'intervalle annoncé.

| Lot | O | M | P | E = (O+4M+P)/6 | σ = (P−O)/6 |
| --- | --- | --- | --- | --- | --- |
| Entraîner et évaluer le premier modèle | 3 | 6 | 15 | 7 | 2 |

### Les biais qui font échouer les estimations

| Biais | Mécanisme | Contre-mesure |
| --- | --- | --- |
| Excès de confiance | On imagine que tout se déroulera normalement | Estimer à trois points, imposer le scénario pessimiste |
| Ancrage | Le premier chiffre entendu influence tous les autres | Estimation silencieuse et simultanée (planning poker) |
| Sophisme de planification | On sous-estime, même en le sachant | Partir des durées réelles des projets passés |
| Pression hiérarchique | « Vous pouvez le faire en deux semaines ? » | Ne jamais négocier l'estimation, négocier le périmètre |
| Syndrome de l'étudiant | Le travail commence à la dernière minute | Jalons intermédiaires courts |
| Loi de Parkinson | Le travail occupe tout le temps disponible | Time-boxing (le sprint, module 4) |

### Le cas particulier de l'IA

Une tâche d'implémentation s'estime ; une tâche de recherche, non. « Atteindre 90 % de précision » n'a pas de durée, car personne ne sait si c'est atteignable avec les données disponibles. La réponse n'est pas d'estimer quand même, mais de **changer la nature de l'engagement** : on ne s'engage pas sur un résultat, on s'engage sur un **effort borné**. Exemple : « Trois jours d'exploration, puis on présente les résultats et on décide de continuer ou d'arrêter. » C'est l'idée du spike, vue au module 4.

## 6. Ordonnancer et suivre (module 0-1)

La WBS dit **quoi** ; l'ordonnancement dit **dans quel ordre et à quelle date** ; le suivi dit **si l'on tient**.

### Les sigles du calcul PERT

| Sigle | Nom | Sens |
| --- | --- | --- |
| DTO | Date de début au plus tôt | Le plus tôt où la tâche peut commencer |
| FTO | Date de fin au plus tôt | DTO + durée |
| DTA | Date de début au plus tard | Le plus tard où elle peut commencer sans retarder le projet |
| FTA | Date de fin au plus tard | DTA + durée |
| Marge totale | DTA − DTO | Retard possible sans retarder la fin du projet |
| Marge libre | DTO du successeur le plus précoce − FTO | Retard possible sans décaler la tâche suivante ; toujours ≤ marge totale |

Une tâche dont la marge totale est nulle est **critique** : tout retard sur elle retarde le projet entier. La suite des tâches critiques forme le **chemin critique**, et c'est **le seul endroit où accélérer produit un effet**.

### La méthode en deux passes

1. **Dessiner le réseau :** une boîte par tâche, une flèche de chaque antécédent vers la tâche.
2. **Passe avant (de gauche à droite) :** la première tâche commence à 0. FTO = DTO + durée. Quand plusieurs tâches précèdent, la DTO est **la plus tardive** de leurs FTO (il faut attendre la dernière).
3. La FTO de la dernière tâche donne **la durée totale du projet**.
4. **Passe arrière (de droite à gauche) :** la dernière tâche a FTA = durée totale. DTA = FTA − durée. Quand plusieurs tâches suivent, la FTA est **la plus précoce** de leurs DTA.
5. **Marges :** marge totale = DTA − DTO ; marge libre = DTO du successeur le plus précoce − FTO.
6. **Chemin critique :** relier les tâches à marge totale nulle, du début à la fin. Vérifier que la somme de leurs durées égale la durée totale.

### L'exercice du cours, corrigé

| Tâche | Description | Durée (j) | Antécédents |
| --- | --- | --- | --- |
| A | Cadrage du besoin | 3 | - |
| B | Extraction du corpus | 5 | A |
| C | Guide d'annotation | 4 | A |
| D | Annotation du corpus | 10 | B, C |
| E | Baseline (modèle simple) | 3 | B |
| F | Entraînement du modèle | 6 | D |
| G | Évaluation et rapport | 4 | E, F |
| H | API de scoring | 5 | F |
| I | Recette | 3 | G, H |

*Diagram: Chemin critique A → B → D → F → H → I : le projet dure 32 jours (réseau PERT de l'exercice · 9 tâches)*

```mermaid
flowchart LR
  A["A · 3 j<br>0→3 / 0→3"]:::crit --> B["B · 5 j<br>3→8 / 3→8"]:::crit
  A --> C["C · 4 j<br>3→7 / 4→8"]
  B --> D["D · 10 j<br>8→18 / 8→18"]:::crit
  C --> D
  B --> E["E · 3 j<br>8→11 / 22→25"]
  D --> F["F · 6 j<br>18→24 / 18→24"]:::crit
  E --> G["G · 4 j<br>24→28 / 25→29"]
  F --> G
  F --> H["H · 5 j<br>24→29 / 24→29"]:::crit
  G --> I["I · 3 j<br>29→32 / 29→32"]:::crit
  H --> I
  classDef crit stroke:#00a862,stroke-width:3px
```

Chaque flèche part d'un antécédent : D attend B et C, G attend E et F, I attend G et H. Le tableau ci-dessous reprend les mêmes dates.

| Tâche | DTO | FTO | DTA | FTA | Marge totale | Marge libre | Critique ? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | 0 | 3 | 0 | 3 | 0 | 0 | Oui |
| B | 3 | 8 | 3 | 8 | 0 | 0 | Oui |
| C | 3 | 7 | 4 | 8 | 1 | 1 | Non |
| D | 8 | 18 | 8 | 18 | 0 | 0 | Oui |
| E | 8 | 11 | 22 | 25 | 14 | 13 | Non |
| F | 18 | 24 | 18 | 24 | 0 | 0 | Oui |
| G | 24 | 28 | 25 | 29 | 1 | 1 | Non |
| H | 24 | 29 | 24 | 29 | 0 | 0 | Oui |
| I | 29 | 32 | 29 | 32 | 0 | 0 | Oui |

Points de calcul à bien comprendre :

- **D commence à 8 :** ses antécédents B et C finissent à 8 et 7 ; on prend la plus tardive, 8.
- **G commence à 24 :** E finit à 11 mais F à 24 ; on attend F.
- **I commence à 29 :** G finit à 28 et H à 29 ; on prend 29. Le projet dure donc **32 jours**.
- **F a une FTA de 24 :** ses successeurs G et H ont des DTA de 25 et 24 ; on prend la plus précoce, 24.
- **E peut glisser de 14 jours** sans retarder le projet, mais de 13 seulement sans retarder G.
- **Chemin critique : A → B → D → F → H → I**, soit 3 + 5 + 10 + 6 + 5 + 3 = 32 jours.

### Le diagramme de Gantt

**On calcule en PERT, on communique en Gantt.** Le Gantt est la représentation du planning, pas sa méthode de calcul.

- **Éléments :** à gauche la liste des tâches, en haut l'échelle de temps, une barre par tâche (début, durée, fin), des flèches pour les dépendances, des losanges pour les jalons.
- **Un bon Gantt montre :** les barres, les liens de dépendance, les jalons en losange, le chemin critique en rouge, les marges en hachuré et la ligne d'avancement à la date du jour.
- **Le construire en 6 étapes :** définir le projet (objectifs, budget, périmètre, délais) ; lister les tâches ; estimer les durées ; identifier les dépendances (fin-début, début-début…) ; placer les barres sur la frise (en reprenant les DTO du PERT) ; choisir un outil (Excel ou logiciel dédié).
- **Ses deux limites :** au-delà d'une cinquantaine de lignes il devient illisible et donne une illusion de maîtrise ; surtout, il suppose que les durées et les enchaînements sont connus à l'avance.

### Le piège de l'avancement déclaratif

Demander « où en es-tu ? » donne toujours « à 90 % ». Les premiers 90 % du travail prennent 90 % du temps, et les 10 % restants prennent les 90 % restants.

- **Règle 0/100 :** une tâche vaut 0 % tant qu'elle n'est pas terminée, 100 % ensuite. Brutal, mais incontestable.
- **Jalonnement fin :** si une tâche est trop longue pour la règle 0/100, on la découpe jusqu'à ce qu'elle tienne dans une unité de suivi.

### La valeur acquise : savoir si l'on est en avance ou en retard

| Sigle | Nom | Question |
| --- | --- | --- |
| VP | Valeur planifiée | Que devrait-on avoir produit à cette date ? |
| VA | Valeur acquise | Qu'a-t-on réellement produit, valorisé au budget prévu ? |
| CR | Coût réel | Combien cela a-t-il coûté ? |

```latex
IPD = \frac{VA}{VP} \qquad IPC = \frac{VA}{CR}
```

- **IPD (indice de performance des délais) inférieur à 1 :** le projet est en retard.
- **IPC (indice de performance des coûts) inférieur à 1 :** il coûte plus cher que prévu.
- **Astuce mémoire :** VA est toujours au numérateur ; on la compare au prévu (VP) pour le délai, au réel (CR) pour le coût.

Exemple : à mi-projet, VP = 100 k€, VA = 80 k€, CR = 110 k€. IPD = 80 / 100 = **0,80** et IPC = 80 / 110 = **0,73**. On a produit 80 % de ce qui était prévu en dépensant 110 % du budget prévu pour ce travail : le projet dérive sur les deux axes.

## 7. Gérer les risques (module 0-1)

**Un risque n'est pas encore survenu.** S'il est survenu, c'est un problème, et cela relève de la gestion d'incident.

- **Danger :** la capacité intrinsèque d'une chose ou d'une situation à causer un dommage. Il existe en permanence, qu'on s'en approche ou non.
- **Risque :** la probabilité qu'un danger cause réellement un préjudice, selon le niveau, la fréquence et le mode d'exposition.

### Étape 1 : formuler cause → événement → conséquence

Formule type : **« Parce que \[cause\], il se peut que \[événement\], ce qui aurait pour effet \[conséquence chiffrée\]. »**

| Inutilisable | Actionnable |
| --- | --- |
| « Problème de données. » | « Parce que les tickets historiques ne sont étiquetés que sur 30 % du corpus, il se peut que le volume d'entraînement soit insuffisant, ce qui plafonnerait la performance sous le seuil d'acceptation et retarderait la recette de 4 semaines. » |

La deuxième formulation montre tout de suite les leviers : annoter davantage, réduire le nombre de catégories, changer d'approche.

### Étape 2 : coter probabilité × impact

On note la probabilité (P) et l'impact (I) de 1 à 5, puis on multiplie : **criticité = P × I**, entre 1 et 25.

| Criticité | Zone | Traitement |
| --- | --- | --- |
| 15 à 25 | Rouge, inacceptable | Plan d'action obligatoire et immédiat |
| 6 à 12 | Orange, à surveiller | Plan de contingence préparé, revue à chaque jalon |
| 1 à 5 | Vert, acceptable | Accepté, consigné, surveillé |

Sur un projet technique, on peut aussi coter la **détectabilité** : un risque très probable mais détecté immédiatement est moins dangereux qu'un risque rare qui ne se voit qu'en production. C'est l'apport de l'**AMDEC** : probabilité × gravité × non-détection.

### Étape 3 : choisir une stratégie

| Stratégie | Principe | Exemple TriagePro |
| --- | --- | --- |
| Éviter | Supprimer la cause, quitte à changer le périmètre | Renoncer au sous-corpus qui contient des données sensibles |
| Réduire | Diminuer la probabilité ou l'impact | Lancer la campagne d'annotation dès la semaine 1 |
| Transférer | Confier le risque à un tiers | Sous-traiter l'annotation avec un engagement de qualité |
| Accepter | Assumer, avec ou sans réserve | Provisionner un budget de réentraînement |

En plus de la stratégie, on prépare un **plan de contingence** : ce qu'on fera si le risque se réalise malgré tout, décidé à froid, avec un **déclencheur observable**. Exemple : « si au 15 novembre l'accord inter-annotateurs reste sous 0,70, on passe de 8 à 4 catégories ».

### Étape 4 : tenir le registre des risques

Une ligne par risque, avec ces colonnes : référence, risque (cause → événement → effet), P, I, criticité, stratégie, action, porteur. Le TD demande en plus un **déclencheur** par risque.

| Réf. | Risque | P | I | Crit. | Stratégie | Action | Porteur |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | Corpus partiellement étiqueté → performance plafonnée | 4 | 5 | 20 | Réduire | Annoter 2 000 tickets | Data scientist |
| R2 | Données nominatives → non-conformité RGPD → arrêt | 3 | 5 | 15 | Éviter | Pseudonymisation, avis du DPO | DPO |
| R3 | Départ du référent métier → recadrage | 2 | 4 | 8 | Réduire | Doubler le référent | Chef de projet |
| R4 | Classes déséquilibrées → modèle biaisé | 4 | 3 | 12 | Réduire | Rééchantillonnage, F1 macro | Data scientist |
| R5 | Rejet par les agents → outil non utilisé | 3 | 5 | 15 | Réduire | 3 agents impliqués dès le cadrage | Resp. support |

Vérifications à faire avant de rendre :

- Chaque risque est formulé cause → événement → effet.
- La criticité est bien P × I, et la stratégie est cohérente avec la zone (un risque rouge a forcément une action).
- Chaque porteur apparaît aussi dans la RACI.
- **Un registre qu'on ne relit pas est un document mort** : on le revoit à chaque jalon, ou à chaque revue de sprint en agile.

## 8. Approches prédictives et choix de méthode (module 2)

La question n'est jamais « quelle méthode est la meilleure ? » mais **« quel est le degré d'incertitude de ce projet ? »**. La cascade et le cycle en V ne sont pas des erreurs historiques : ils restent la référence là où le périmètre est imposé.

### La cascade

Des phases séquentielles : **Besoins → Spécifications → Conception → Implémentation → Tests → Mise en service → Maintenance**. Chaque phase produit un document validé qui sert d'entrée à la suivante, et se termine par une **revue de passage** : un jalon formel où le commanditaire valide avant d'autoriser la suite. C'est ce qui donne à la fois la traçabilité et la rigidité.

| Ce qu'elle apporte | Pourquoi c'est utile |
| --- | --- |
| Visibilité contractuelle | Le client sait ce qu'il achète avant de payer : indispensable en marché public ou au forfait |
| Traçabilité documentaire | Chaque exigence est reliée à une conception et à un test : exigé par les certifications |
| Planification des ressources | On sait six mois à l'avance quand on aura besoin du spécialiste réseau |
| Coordination à grande échelle | Quand quinze équipes dépendent les unes des autres, la synchronisation par jalons reste la plus simple |

Quand la cascade est la bonne réponse :

- **Exigences figées :** appel d'offres public, migration réglementaire, mise en conformité.
- **Erreur catastrophique :** une défaillance en production est irréversible.
- **Domaine maîtrisé :** l'équipe a déjà fait la même chose dix fois.
- **Client indisponible :** il ne peut pas être présent en continu et valide par jalons.
- Exemple : une mise en conformité RGPD, avec une date limite légale et un périmètre fixé par un texte, n'a rien à gagner d'un backlog priorisable.

### Le cycle en V

C'est une cascade « repliée » : à chaque phase de conception correspond, en miroir, une phase de test qui vérifie exactement ce que cette phase a défini.

| Branche descendante (conception) | Branche montante (vérification) | Ce que le test vérifie |
| --- | --- | --- |
| Analyse des besoins | Recette / validation | Le système répond-il au besoin exprimé ? |
| Spécifications fonctionnelles | Tests système | Le système fait-il ce qui était spécifié ? |
| Conception architecturale | Tests d'intégration | Les composants s'assemblent-ils correctement ? |
| Conception détaillée | Tests unitaires | Chaque module fait-il ce qu'il doit ? |
| Codage | (pointe du V) | - |

**L'apport réel du V :** les tests d'un niveau s'écrivent pendant la conception de ce niveau. Écrire le plan de recette en même temps que l'analyse des besoins oblige à rendre chaque exigence vérifiable, car **une exigence non testable est une exigence mal écrite**. Exemple : « le système doit être performant » devient « le système répond en moins de 200 ms au 95e percentile sous 500 requêtes par seconde ». C'est le même réflexe que la Definition of Done en Scrum.

Où le V est imposé (une défaillance coûte des vies ou des sommes irrécupérables, et une autorité exige la traçabilité) :

| Secteur | Norme | Objet |
| --- | --- | --- |
| Aéronautique | DO-178C | Traçabilité exigence, code et test du logiciel embarqué |
| Automobile | ISO 26262 | Sécurité fonctionnelle des systèmes embarqués |
| Ferroviaire | EN 50128 | Systèmes de signalisation |
| Médical | IEC 62304 | Logiciel de dispositif médical |
| Spatial et défense | - | Pas de seconde chance après le lancement |

### Les référentiels

Un référentiel n'est pas une méthode : il ne dit pas comment faire, il dit **ce qu'il ne faut pas oublier**.

| Référentiel | Éditeur | Nature | À retenir |
| --- | --- | --- | --- |
| PMBOK 7 | PMI (États-Unis) | Corpus de connaissances | 12 principes, 8 domaines de performance ; orienté principes, ouvert à l'agile |
| PRINCE2 | AXELOS (Royaume-Uni) | Méthode structurée | 7 principes, 7 thèmes, 7 processus ; gouvernance et justification permanente |
| ISO 21500 / 21502 | ISO | Norme | Vocabulaire et lignes directrices ; référence neutre |
| ICB 4 | IPMA | Référentiel de compétences | Centré sur les compétences de la personne |

Moyen mnémotechnique : PRINCE2 = « 7, 7, 7 » ; PMBOK 7 = « 12 et 8 ».

### Les trois limites du prédictif

1. **L'effet tunnel :** entre la validation des spécifications et la première démonstration, le client ne voit rien. Sur un projet de 18 mois, c'est un an sans retour. Entre-temps, le besoin a bougé (concurrence, réglementation, réorganisation), et le client découvre en recette que ce qu'il a signé n'est pas ce qu'il voulait.
2. **Le coût croissant du changement :** plus une erreur est découverte tard, plus elle coûte cher à corriger.

| Phase où l'erreur est détectée | Coût relatif de correction |
| --- | --- |
| Spécifications | 1 |
| Conception | 5 |
| Codage | 10 |
| Tests | 20 |
| Production | 100 et plus |

Les facteurs exacts sont discutés et l'intégration continue aplatit la courbe, mais l'ordre de grandeur tient. **L'agilité ne supprime pas ce coût : elle fait découvrir les erreurs plus tôt**, en livrant quelque chose d'utilisable toutes les deux semaines plutôt qu'un document.

3. **Le changement géré par le contrat :** toute demande nouvelle passe par évaluation d'impact, devis, validation, avenant. La procédure est saine (elle protège les deux parties) mais a deux effets pervers : le client demande tout dès le départ, y compris ce dont il n'est pas sûr, et chaque changement devient une négociation commerciale plutôt qu'une décision produit. Or une part importante des fonctionnalités développées est rarement ou jamais utilisée : c'est l'argument économique le plus fort pour une livraison priorisable.

### Outil 1 : la matrice de Stacey

Deux axes : l'**accord sur quoi faire** (exigences) et la **certitude sur comment le faire** (technologie).

| Zone | Exigences | Technologie | Approche adaptée |
| --- | --- | --- | --- |
| Simple | Connues et stables | Maîtrisée | Prédictif : cascade, cycle en V |
| Complexe côté besoin | Floues ou changeantes | Maîtrisée | Adaptatif : Scrum |
| Complexe côté technique | Connues | Nouvelle ou incertaine | Adaptatif avec spikes techniques |
| Chaotique | Inconnues | Inconnue | Exploration pure : prototypes jetables |

**Un projet IA est généralement complexe sur les deux axes** : le métier ne sait pas ce qu'il veut avant d'avoir vu des résultats, et personne ne sait si les données permettent d'atteindre la performance espérée.

### Outil 2 : le framework Cynefin

| Domaine | Relation cause-effet | Mode d'action | Exemple |
| --- | --- | --- | --- |
| Clair | Évidente pour tous | Constater, classer, appliquer | Déployer un serveur web standard |
| Compliqué | Analysable par un expert | Constater, analyser, appliquer | Dimensionner une architecture distribuée |
| Complexe | Visible seulement après coup | Expérimenter, observer, réagir | Construire un modèle de prédiction métier |
| Chaotique | Inexistante | Agir, observer, réagir | Gérer un incident de production majeur |
| Confusion | On ne sait pas où l'on est | Découper le problème | L'état par défaut de beaucoup de projets |

**Compliqué n'est pas complexe.** Un problème compliqué a une bonne réponse, même difficile à trouver (un expert peut la calculer). Un problème complexe n'en a pas : on ne peut que tenter, mesurer et ajuster. Retenir l'ordre des verbes : en *compliqué* on analyse avant d'agir, en *complexe* on expérimente avant de comprendre, en *chaotique* on agit d'abord.

### Outil 3 : la grille de décision en six questions

| Question | Plutôt prédictif | Plutôt agile |
| --- | --- | --- |
| Les exigences vont-elles changer ? | Non, elles sont figées | Oui, ou on ne sait pas |
| Le client est-il disponible ? | Non, il valide par jalons | Oui, en continu |
| Peut-on livrer par morceaux utiles ? | Non, c'est tout ou rien | Oui |
| Que coûte une erreur en production ? | Des vies, ou l'irrécupérable | Un correctif |
| Une certification impose-t-elle la traçabilité ? | Oui | Non |
| L'équipe est-elle stable et colocalisée ? | Peu importe | C'est un facteur de réussite |

Aucune question ne porte sur la mode du moment.

### L'hybride est le cas majoritaire

- **Cadrage prédictif, réalisation agile :** budget, jalons contractuels et architecture fixés en amont, puis développement en sprints dans cette enveloppe. C'est le montage dominant en grande DSI.
- **V au niveau système, agile au niveau composant :** dans l'embarqué, la certification impose le V au niveau système, mais les équipes logicielles itèrent à l'intérieur des phases.
- **Le choix se fait partie par partie :** un même projet peut avoir un V sur son module de sécurité et du Scrum sur son interface.

### Comment répondre à l'exercice « classer un projet »

Pour chaque projet : position dans Stacey, domaine Cynefin, approche choisie, et l'argument en **une seule phrase**.

| Projet | Approche | Argument |
| --- | --- | --- |
| Migration du core banking (régulateur, date légale, 40 personnes) | Prédictif | Le périmètre est fixé par un texte réglementaire : il n'est pas priorisable, et la date est imposée |
| POC de détection de fraude (3 personnes, 3 mois, signal incertain) | Exploration bornée | Aucun résultat garanti : time-box de 3 mois, jalons de décision à 4 et 8 semaines |
| Site vitrine d'association (2 personnes, 3 semaines) | Itératif léger | Trop petit pour une méthode : deux ou trois itérations de maquette suffisent |
| Freinage d'urgence autonome (ISO 26262, vision par apprentissage) | Hybride imposé | V au niveau système pour la certification, itérations sur le composant d'apprentissage |
| Refonte de data warehouse (18 mois, 6 sources) | Hybride | Architecture cadrée en amont, domaines métier livrés par incréments |
| Chatbot RH sur LLM (périmètre flou, techno instable) | Adaptatif strict | Ni le besoin ni la technologie ne sont stables : livrer étroit et vite, puis mesurer l'usage |

- **Le piège du site vitrine :** proposer Scrum complet sur 3 semaines à 2 personnes. Le coût des cérémonies dépasserait le projet : savoir *ne pas* appliquer une méthode fait partie de la compétence.
- **Le cas le plus riche, le freinage :** certification et apprentissage cohabitent mal, et aucune réponse industrielle n'est pleinement satisfaisante aujourd'hui.
- **Le core banking doit être défendu :** qu'apporterait un backlog priorisable quand la loi impose le périmètre ?
- **La fraude :** la bonne réponse n'est ni cascade ni Scrum, mais un effort borné avec critère d'arrêt, c'est-à-dire un spike.

## 9. La culture agile (module 3)

L'agilité est l'aboutissement de trente ans de tentatives, pas une invention de 2001.

### D'où vient l'agilité

**Garmisch, 1968 :** à la conférence de l'OTAN sur le génie logiciel, on pose le diagnostic de la « crise du logiciel ». Le matériel progresse vite, le logiciel ne suit pas : budgets dépassés, retards, résultat qui ne correspond pas au besoin. Le problème n'a jamais été résolu ; on a seulement appris à le contourner, et l'agilité est l'une de ces façons, pas une solution définitive.

| Année | Apport | Auteur |
| --- | --- | --- |
| 1986 | *The New New Product Development Game* (Harvard Business Review) : les équipes performantes avancent comme une mêlée (*scrum*), pas comme un relais. C'est l'origine du mot Scrum | Takeuchi et Nonaka |
| 1991 | RAD (Rapid Application Development) : prototypage et cycles courts | James Martin |
| 1994 | DSDM : time-boxing et priorisation MoSCoW (créée par Dai Clegg, Oracle UK) | Consortium DSDM |
| 1995 | Scrum formalisé et présenté à la conférence OOPSLA (Austin, Texas) | Schwaber et Sutherland |
| 1996 | Extreme Programming (XP), sur le projet de paie C3 de Chrysler | Kent Beck |
| 1997 | Feature Driven Development (FDD) | Jeff De Luca |
| 2001 | Manifeste agile | 17 signataires |

### Les quatre valeurs du Manifeste

Ce sont des **préférences, pas des interdits** : on valorise davantage ce qui est à gauche, mais rien de ce qui est à droite n'est rejeté. Chaque contresens vient de l'oubli de cette nuance.

| Valeur | Ce que ça veut dire | Le contresens | Le test concret |
| --- | --- | --- | --- |
| **Les individus et leurs interactions** plutôt que les processus et les outils | Une bonne équipe avec un mauvais processus fait mieux qu'une mauvaise équipe avec un processus parfait | « On n'a pas besoin de processus. » Faux : Scrum est un processus aux règles strictes | Quand deux personnes doivent se parler, le font-elles, ou ouvrent-elles un ticket parce que c'est la procédure ? |
| **Un logiciel qui fonctionne** plutôt qu'une documentation exhaustive | La seule mesure fiable de l'avancement est du code qui tourne ; un document validé ne prouve rien | « On ne documente plus. » Le mot clé est *exhaustive* : on écrit la documentation qui sert à quelqu'un | Un nouvel arrivant peut-il démarrer seul avec le README ? |
| **La collaboration avec le client** plutôt que la négociation contractuelle | Le contrat protège des situations dégradées mais ne crée pas de valeur ; un client présent chaque semaine empêche la dérive | « On n'a plus besoin de contrat. » En prestation il existera toujours, rédigé autrement : engagement de capacité, révision du backlog | Le client est-il joignable dans la journée ? |
| **L'adaptation au changement** plutôt que le suivi d'un plan | Un plan est une hypothèse sur l'avenir ; quand la réalité le contredit, c'est le plan qui a tort | « On ne planifie plus. » C'est l'inverse : on planifie plus souvent, à chaque sprint et chaque jour | Sur quel horizon planifie-t-on finement : deux semaines ou dix-huit mois ? |

**Le cas de l'IA :** un projet de machine learning documente *plus* qu'un projet classique : provenance des données, transformations, hyperparamètres, graine aléatoire, résultats d'expériences et pistes écartées. Sans ces traces le résultat n'est pas reproductible, et **une expérience non reproductible n'a aucune valeur**, ni scientifique ni industrielle.

Vrai ou faux (toutes ces affirmations sont **fausses**) :

- « En agile, on ne documente pas » : on ne documente pas de manière exhaustive et inutile.
- « En agile, on ne planifie pas » : on planifie plus souvent, sur un horizon plus court.
- « Scrum n'est pas un processus » : c'est un cadre avec des règles strictes.
- « Le Manifeste rejette les contrats » : il préfère la collaboration, il ne supprime pas le cadre juridique.

### Les douze principes, regroupés en cinq intentions

Récités à la suite, les douze principes sont indigestes ; regroupés par intention, ils deviennent utilisables.

| Intention | Principes | Ce que ça donne concrètement |
| --- | --- | --- |
| Livrer de la valeur | 1, 3, 7 | Une démonstration utilisable tous les 15 jours, pas un rapport d'avancement |
| Accueillir le changement | 2, 4 | Un backlog repriorisable, un Product Owner joignable au quotidien |
| Faire confiance aux personnes | 5, 6, 11 | On confie le problème à l'équipe, pas la solution |
| Tenir dans la durée | 8, 9, 10 | Rythme soutenable, excellence technique, simplicité |
| S'améliorer | 12 | Une rétrospective qui produit des actions portées et datées |

| Principe | Traduction opérationnelle |
| --- | --- |
| Satisfaire le client par des livraisons rapides et régulières | Une démo utilisable tous les 15 jours |
| Livrer fréquemment, de quelques semaines à quelques mois, de préférence en cycles courts | La fréquence de livraison est une décision d'équipe, pas une contrainte subie |
| Un logiciel qui fonctionne est la principale mesure d'avancement | Le burndown mesure des incréments terminés, jamais des tâches commencées |
| Accueillir positivement les changements, même tard dans le projet | Le backlog se repriorise à chaque sprint, sans se négocier comme un avenant |
| Métiers et développeurs travaillent ensemble au quotidien | Un PO joignable, pas un comité qui répond en trois semaines |
| (5) Bâtir le projet autour de personnes motivées, leur donner l'environnement et la confiance | L'équipe décide comment elle réalise |
| (6) Le face-à-face est le moyen le plus efficace de transmettre l'information | Un point de cinq minutes vaut mieux que quinze messages |
| (8) Un rythme soutenable indéfiniment | Pas de sprint à 40 points quand la vélocité est à 25 ; les heures supplémentaires chroniques sont un signal d'échec |
| (9) Une attention continue à l'excellence technique | Tests automatisés, refactoring, intégration continue : sans eux, la vélocité s'effondre au bout de six mois |
| (10) La simplicité, l'art de maximiser le travail non fait | Ne pas construire ce dont personne n'a besoin |
| (11) Les meilleures architectures émergent d'équipes auto-organisées | Pas d'architecte qui décide seul dans un document |
| (12) À intervalles réguliers, l'équipe réfléchit et s'ajuste | La rétro produit des actions portées et datées, sinon c'est une réunion de défoulement |

Les deux principes « les plus violents » :

- **Le 10, maximiser le travail non fait :** une fonctionnalité non écrite ne coûte rien à maintenir, n'a aucun bug et ne crée aucune dette. C'est le plus difficile à appliquer pour un ingénieur.
- **Le 9, l'excellence technique :** c'est la condition de survie de tous les autres. Une équipe qui livre vite sans tests ni refactoring accélère trois mois, puis ralentit jusqu'à l'arrêt.

### Les racines Lean

Une partie de l'agilité vient du système de production **Toyota**, formalisé par **Taiichi Ohno** à partir des années 1950, et transposé au logiciel par **Mary et Tom Poppendieck** en 2003. L'idée : chasser tout ce qui ne crée pas de valeur.

| Gaspillage industriel | Équivalent logiciel | Exemple concret |
| --- | --- | --- |
| Surproduction | Fonctionnalités non demandées | Un paramétrage générique construit « au cas où » |
| Stocks | Travail commencé et non livré | Quinze branches ouvertes, rien en production |
| Attentes | Délais de validation | Trois jours pour obtenir un accès à une base |
| Transport | Passages de main entre équipes | Un ticket qui traverse quatre services |
| Mouvements | Changements de contexte | Un développeur sur trois projets simultanés |
| Sur-traitement | Processus trop lourds | Un comité pour changer un libellé |
| Défauts | Bugs, reprises, malentendus | Une fonctionnalité redéveloppée après recette |

Les Poppendieck ajoutent un **huitième gaspillage**, souvent le plus coûteux : **le talent inexploité**, quand l'organisation empêche les gens de contribuer à ce qu'ils savent faire.

**Flux poussé ou flux tiré ?**

- **Flux poussé :** chaque étape produit au maximum de sa capacité et transmet à la suivante. Les stocks s'accumulent devant l'étape la plus lente.
- **Flux tiré :** une étape ne produit que lorsque l'étape suivante est prête à recevoir. Le rythme est donné par la contrainte, et le travail en cours reste borné.
- **Exemple :** si la recette traite deux fonctionnalités par semaine, en développer huit ne fait pas avancer le produit ; cela crée un stock de code non validé qui vieillit. C'est l'origine de la **limite de travail en cours (WIP)**.

### L'empirisme : pourquoi l'agilité fonctionne

C'est la notion la plus théorique du module : les valeurs et principes disent *comment se comporter*, l'empirisme explique *pourquoi ça marche*.

|  | Processus défini | Processus empirique |
| --- | --- | --- |
| Hypothèse | Mêmes entrées, mêmes sorties | Le résultat ne se déduit pas des entrées |
| Pilotage | On planifie une fois, on exécute | On observe, on ajuste, on recommence |
| Exemple | Presser une pièce, compiler du code | Développer un produit nouveau, entraîner un modèle |
| Ce qui marche | La planification détaillée | Les boucles de rétroaction courtes |

Un processus ne se pilote de façon définie que si on le connaît assez pour prédire ses sorties ; le développement d'un produit nouveau ne remplit jamais cette condition.

Les trois piliers de l'empirisme :

- **Transparence :** tous les acteurs voient le même état, défini de la même façon. C'est la raison d'être de la Definition of Done.
- **Inspection :** on examine assez souvent pour détecter une dérive avant qu'elle coûte cher, sans gêner le travail.
- **Adaptation :** si l'inspection révèle une déviation, on ajuste immédiatement. Sinon la boucle ne sert à rien.

Vous pratiquez déjà l'empirisme en TP de machine learning : hypothèse, entraînement, mesure, ajustement. L'agilité applique la même boucle à l'organisation du travail.

### Les anti-patterns

**L'agile-washing :** adopter le vocabulaire sans changer les pratiques. Quatre symptômes :

- **Les réunions renommées :** le suivi hebdomadaire s'appelle « sprint », mais le périmètre annuel reste figé et le budget est voté pour dix-huit mois.
- **Le rôle renommé :** le chef de projet s'appelle Scrum Master et continue d'assigner les tâches.
- **Le backlog qui n'en est pas un :** la liste des spécifications découpée en morceaux, sans priorisation réelle ni possibilité de retirer quoi que ce soit.
- **La rétro sans suite :** la rétrospective existe, mais aucune action n'en sort jamais.

**Le Scrum-but** (« on fait Scrum, *mais*… ») :

| Ce qu'on entend | Ce que cela supprime |
| --- | --- |
| « …mais sans Product Owner » | La décision de priorité : sans arbitre unique, tout est prioritaire |
| « …mais on ajoute des tâches en cours de sprint » | L'engagement de l'équipe : plus aucune prévision n'a de sens |
| « …mais pas le temps pour la rétrospective » | L'amélioration continue : l'équipe répétera ses erreurs |
| « …mais la Definition of Done exclut les tests » | La transparence : « terminé » ne veut plus rien dire |

Un Scrum-but n'est pas toujours illégitime : il faut **savoir ce qu'on perd et l'avoir décidé**, plutôt que de le subir.

Quatre questions qui révèlent la maturité agile réelle d'une équipe (utiles en stage) :

1. L'équipe peut-elle retirer quelque chose du périmètre, ou seulement en ajouter ?
2. Qui décide de l'ordre du backlog : une personne, ou un comité ?
3. Quelle est la dernière action concrète issue d'une rétrospective ?
4. Que signifie exactement « terminé » ici, et qui l'a défini ?

### L'atelier Ball Point Game

Conçu par Boris Gloger, il fait vivre en 35 minutes l'itération, l'estimation et la rétrospective.

- **Les cinq règles :** chaque balle est touchée par tous les membres ; elle doit avoir un temps de vol (pas de passage main à main) ; pas de passe à son voisin immédiat ; départ et arrivée chez la même personne ; une balle tombée ne compte pas.
- **Le cycle, répété cinq fois :** estimation (2 min, combien de balles on pense réussir), itération (2 min, score réel), rétrospective (2 min, on ajuste l'organisation).
- **Ce qui se produit systématiquement :** le score final vaut 5 à 10 fois celui du premier tour, sans changer de règle, de matériel ni d'effectif. Seule l'organisation a changé, et c'est l'équipe qui l'a changée. Au tour 5, l'estimation devient très proche du résultat.

| Question du débriefing | Ce qu'il faut en retenir |
| --- | --- |
| Comment l'estimation a-t-elle évolué ? | On ne sait pas estimer ce qu'on n'a jamais fait ; la vélocité se mesure, elle ne se décrète pas |
| Qui a décidé des améliorations ? | Personne de l'extérieur : l'équipe s'est auto-organisée (principe 11) |
| À quel tour est venue la meilleure idée ? | Presque jamais au premier : il faut avoir essayé pour voir le problème (empirisme) |
| Et avec une seule itération de 10 minutes ? | Le score du tour 1 en plus long : la valeur vient du nombre de boucles, pas du temps disponible |
| Qu'est-il arrivé aux balles tombées ? | Elles ne comptent pas : une fonctionnalité à moitié faite vaut zéro (règle 0/100, Definition of Done) |
| Lancer plus de balles a-t-il aidé ? | Non, plus de balles sont tombées : limiter le travail en cours augmente le débit |

## 10. Scrum : le cadre (module 4)

**Scrum est un cadre, pas une méthode.** Il organise le travail mais ne rend pas compétent : une équipe peut faire Scrum correctement et produire du mauvais logiciel. Sans pratiques d'ingénierie, Scrum est une coquille vide.

|  | Ce que Scrum impose | Ce que Scrum ne dit pas |
| --- | --- | --- |
| Structure | 3 responsabilités, 3 artefacts, 5 événements | Comment répartir le travail dans l'équipe |
| Rythme | Un sprint de durée fixe, d'un mois au plus | Quelle durée précise choisir |
| Transparence | Une Definition of Done partagée | Ce qu'elle contient |
| Pratiques | Rien du tout | Tests, intégration continue, revue de code : c'est XP (module 5) |

Pour retenir les chiffres : **3 – 3 – 5** (responsabilités, artefacts, événements) et **5 valeurs**.

### Les cinq valeurs

| Valeur | Ce qu'elle implique concrètement |
| --- | --- |
| Engagement | L'équipe s'engage sur un objectif de sprint, pas sur une liste exhaustive de tâches |
| Focus | Un sprint, un objectif. Pas cinq chantiers en parallèle |
| Ouverture | On dit ce qui ne va pas, y compris au commanditaire, et tôt |
| Respect | On suppose la compétence et la bonne foi de l'autre |
| Courage | On annonce une mauvaise nouvelle, on refuse un ajout en cours de sprint, on dit qu'on ne sait pas |

**Le courage est la valeur critique en IA.** Dire « après trois sprints, les données ne permettent pas d'atteindre le seuil visé, il faut changer d'approche ou arrêter » demande du courage ; le taire coûte six mois.

### La nuance du Scrum Guide 2020 : un objectif, pas une liste

L'équipe s'engage à poursuivre un **Sprint Goal**, avec une prévision de ce qui devrait y contribuer. **La prévision peut bouger, l'objectif non.** Si une story s'avère plus lourde que prévu, l'équipe peut en négocier le périmètre avec le Product Owner tant que l'objectif reste atteignable. Un sprint sans objectif n'est qu'une liste, et tout écart devient un échec.

### Les trois responsabilités

Une seule Scrum Team de **dix personnes au plus**. Depuis 2020, on parle de *responsabilités*, pas de *rôles*.

|  | Product Owner | Scrum Master | Developers |
| --- | --- | --- | --- |
| Responsabilité | Maximiser la valeur du produit | L'efficacité de l'équipe | Produire un incrément utilisable à chaque sprint |
| Ce qu'il fait | Définit le Product Goal ; écrit ou fait écrire le backlog ; **ordonne le backlog** (cet ordre s'impose à tous) ; accepte ou refuse l'incrément | Lève les obstacles que l'équipe ne peut pas lever seule ; protège le sprint des ajouts ; fait respecter le cadre et l'explique à l'extérieur ; coache vers l'auto-organisation | S'auto-organisent (décident comment faire) ; sont pluridisciplinaires ; sont collectivement responsables du sprint |
| Ce qu'il ne fait pas | Assigner des tâches ; décider comment c'est implémenté ; ajouter du travail pendant le sprint ; servir de relais passif | Assigner des tâches ; évaluer les personnes ; décider du contenu du backlog ; rendre compte à la hiérarchie à la place de l'équipe | Attendre une équipe extérieure pour finir ; travailler en silos ; dire « c'était la tâche de Marc » |
| En projet IA | Doit comprendre assez de data science pour arbitrer entre performance et coût des données ; un PO purement métier demandera 95 % de précision sans mesurer ce que cela implique | S'il disparaît une semaine, une équipe mature continue ; si l'équipe s'arrête, c'était un chef de projet déguisé | L'équipe inclut data scientist, data engineer et développeur ; piège : le data scientist isolé sur son notebook trois sprints sans rien intégrer |

À retenir : **le PO est une personne, jamais un comité.** **Le Scrum Master n'a aucune autorité hiérarchique et n'assigne pas de tâches.** Le terme « Developers » couvre toutes les compétences nécessaires, pas seulement le code.

Les quatre faux amis :

| On entend | La réalité |
| --- | --- |
| « Le Scrum Master est le chef de l'équipe » | Faux : il n'a aucune autorité hiérarchique |
| « Le Product Owner est le client » | Non : il représente le client mais fait partie de la Scrum Team |
| « L'architecte décide, l'équipe exécute » | Contraire au principe 11 : les architectures émergent d'équipes auto-organisées |
| « Chacun sa spécialité » | Risque de silos : l'équipe doit pouvoir livrer même si une personne manque |

### Les trois artefacts et leurs engagements

Chaque artefact porte un **engagement** : une déclaration qui le rend mesurable. C'est l'apport principal de la version 2020.

| Artefact | Engagement | Question à laquelle il répond | Description |
| --- | --- | --- | --- |
| Product Backlog | Product Goal | Où va le produit ? | Liste ordonnée, vivante, émergente. Le haut est détaillé et estimé, le bas reste grossier |
| Sprint Backlog | Sprint Goal | Pourquoi ce sprint ? | Le Sprint Goal, les éléments sélectionnés et le plan de réalisation, ajustable chaque jour |
| Increment | Definition of Done | Quand est-ce vraiment fini ? | Un pas concret vers le Product Goal, utilisable et cumulatif. Publiable, même s'il n'est pas publié |

Moyen mnémotechnique : chaque artefact est associé à son « Goal » ou à son « Done », dans l'ordre Produit → Sprint → Incrément.

### La Definition of Done d'un livrable de modèle

Sans Definition of Done partagée, pas de transparence, donc pas de Scrum. Pour une story de machine learning, on y ajoute ces critères :

| Critère propre au ML | Pourquoi |
| --- | --- |
| Expérience reproductible : code, données versionnées, graine fixée | Sans cela, le résultat n'est pas vérifiable |
| Métrique mesurée sur un jeu de test figé | Sinon la performance annoncée est fausse |
| Résultat consigné au journal d'expériences, échecs compris | Un échec documenté évite de refaire la même tentative |
| Comparaison à la baseline précédente | Une amélioration non comparée ne prouve rien |
| Vérification d'absence de fuite entre train et test | Le défaut le plus fréquent et le plus coûteux |
| Performance analysée par sous-groupe | Une moyenne masque un échec total sur une classe minoritaire |

**Une story de ML est terminée quand quelqu'un d'autre peut reproduire le score à partir du dépôt**, pas quand le notebook affiche un bon score.

### Les cinq événements

| Événement | Durée max (sprint de 2 semaines) | Objectif |
| --- | --- | --- |
| Sprint | 2 semaines | Produire un incrément utilisable |
| Sprint Planning | 4 h | Décider pourquoi, quoi et comment |
| Daily Scrum | 15 min par jour | Ajuster le plan vers le Sprint Goal |
| Sprint Review | 2 h | Inspecter l'incrément et adapter le backlog |
| Rétrospective | 1 h 30 | Améliorer la façon de travailler |

Le Scrum Guide donne des **maxima, pas des objectifs** : une planification qui prend une heure et qui suffit est une bonne planification.

**Sprint Planning : trois questions, dans cet ordre**

1. **Pourquoi ce sprint a-t-il de la valeur ?** Le Sprint Goal, proposé par le PO et discuté avec l'équipe.
2. **Que peut-on livrer ?** L'équipe sélectionne selon sa capacité et sa vélocité passée ; c'est elle qui décide combien.
3. **Comment le travail sera-t-il fait ?** Découpage en tâches, par les Developers seuls.

Erreurs classiques : commencer par la question 2 sans savoir pourquoi ; laisser le PO annoncer le contenu ; oublier la capacité réelle (congés, examens, astreinte).

**Daily Scrum et ses quatre dérives.** Le format des trois questions n'est plus imposé et produit souvent un tour de table stérile. Alternative : parcourir le tableau de droite à gauche, en partant de ce qui est presque fini.

| Dérive | Symptôme | Correction |
| --- | --- | --- |
| Le daily-rapport | Chacun parle au Scrum Master | Se parler entre soi, regarder le tableau |
| Le daily-résolution | On résout un problème technique à dix | Noter le point, le traiter après à deux ou trois |
| Le daily de 45 minutes | La time-box n'est pas tenue | Un chronomètre visible, sans exception |
| Le daily sans blocage | Personne ne dit jamais être bloqué | Problème de sécurité psychologique, pas de format |

**Sprint Review :** une réunion de travail, pas une présentation. On démontre l'incrément réel sur l'environnement de recette ; seul ce qui est Done est montré ; on adapte le backlog dans la foulée. En IA, on ne projette pas une matrice de confusion : on montre le comportement sur dix tickets réels, avec la prédiction et l'avis d'un agent. Les erreurs intéressent autant que les réussites.

**Rétrospective :** le seul événement où l'équipe parle d'elle-même. Elle produit une à trois actions, portées par une personne et datées ; la suivante commence par les relire.

## 11. Le backlog : rédiger, découper, estimer, prioriser (module 4)

C'est la partie la plus opérationnelle du cours, et celle du TP noté : 15 à 20 user stories, un Product Goal, puis le sprint planning du sprint 1.

### Rédiger une user story

Format : **« En tant que ‹rôle›, je veux ‹action›, afin de ‹bénéfice›. »** Le rôle dit pour qui, l'action dit quoi, le bénéfice dit pourquoi.

| Ce qu'on reçoit souvent | La même, utilisable |
| --- | --- |
| « Je veux un bouton d'export CSV. » Pas de rôle, pas de bénéfice : on ne peut ni la prioriser, ni proposer moins cher, ni savoir quand elle est finie. | « En tant qu'agent de support de niveau 1, je veux voir la catégorie proposée par le modèle dès l'ouverture du ticket, afin de ne plus la chercher moi-même dans la liste des huit catégories. » |

Critères d'acceptation de cette story : la catégorie s'affiche avant toute action de l'agent ; sous 0,60 de confiance, le système affiche « incertain » plutôt qu'une catégorie ; l'agent corrige en un clic et sa correction est enregistrée.

Les **3C** d'une story :

- **Card (la carte) :** courte, elle tient sur un post-it et ne décrit pas la solution technique.
- **Conversation (l'échange) :** elle a lieu au moment de réaliser ; c'est là qu'arrive le détail, pas dans la carte.
- **Confirmation (les critères) :** comment saura-t-on que c'est fait ? Écrits **avant** de commencer, jamais après.

### Vérifier une story avec INVEST

| Lettre | Critère | Ce qu'on vérifie | La question à poser |
| --- | --- | --- | --- |
| I | Independent | On peut la livrer sans attendre une autre story | Peut-on la faire en premier ? |
| N | Negotiable | Elle dit le besoin, pas la solution technique imposée | Existe-t-il une autre façon de servir ce besoin ? |
| V | Valuable | Quelqu'un en tire un bénéfice identifiable | Qui serait déçu si on la retirait ? |
| E | Estimable | L'équipe peut l'estimer ; sinon il manque de l'information | Que faudrait-il savoir pour chiffrer ? |
| S | Small | Elle tient dans un sprint, idéalement quelques jours | Tient-elle en moins de la moitié du sprint ? |
| T | Testable | Ses critères d'acceptation sont vérifiables | Comment prouve-t-on que c'est fait ? |

Diagnostic d'une mauvaise story : « En tant que PO, je veux un modèle performant afin que les agents soient contents. »

- **V** raté : le PO n'est pas l'utilisateur.
- **T** raté : « performant » et « contents » ne se vérifient pas.
- **S** raté : aucune borne.
- **E** raté : impossible à estimer en l'état.

**Le « E » est le détecteur de spike** : si l'équipe ne peut pas estimer parce qu'elle ignore si c'est faisable, on ne devine pas un chiffre, on crée un spike.

### Découper verticalement, jamais horizontalement

|  | Découpage horizontal (à proscrire) | Découpage vertical (la bonne approche) |
| --- | --- | --- |
| Principe | Une story par couche technique | Chaque story traverse toutes les couches (données, API, interface) sur un périmètre réduit |
| Exemple | « Créer le schéma de base », puis « développer l'API », puis « faire l'interface » | « Classer un ticket dans les 3 catégories les plus fréquentes », puis « étendre aux 8 », puis « ajouter l'urgence » |
| Si le sprint s'arrête après 2 stories sur 3 | Rien à montrer : aucune couche n'est démontrable seule, la valeur n'arrive qu'à la fin | La première story est déjà démontrable, utilisable, et donne un retour utilisateur |

Deux découpages propres à l'IA :

- **Par complexité de modèle :** d'abord une baseline par règles sur mots-clés, ensuite seulement un modèle appris. La baseline fixe le seuil à battre et sort en deux jours.
- **Par volume :** d'abord 100 tickets traités de bout en bout, ensuite le corpus complet. Le pipeline est validé avant d'y mettre les moyens.

### Les stories particulières d'un projet IA

| Type | Exemple | Particularité |
| --- | --- | --- |
| Spike | 3 jours pour établir si les données permettent de dépasser 0,70 de F1 macro | Le livrable est une décision, pas une fonctionnalité |
| Story de données | Un corpus de 2 000 tickets annotés par deux personnes | Le rôle est interne (data scientist), et c'est acceptable |
| Story de baseline | Classer par règles sur mots-clés, pour disposer d'un point de comparaison | Toujours la première story de modèle |
| Story de monitoring | Alerter si la distribution des prédictions dévie de plus de 15 % sur 7 jours | Presque toujours oubliée du backlog initial |

**Comment rédiger un spike** : quatre rubriques, toujours les mêmes.

- **Question :** peut-on dépasser 0,70 de F1 macro sur les 8 catégories avec les 180 000 tickets correctement étiquetés ?
- **Effort borné :** 3 jours-homme, deux personnes, et on s'arrête au bout de 3 jours quel que soit le résultat.
- **Livrable :** une note d'une page et une décision prise en revue : on continue à 8 catégories, on redescend à 4, ou on abandonne.
- **Hors périmètre :** du code réutilisable, un modèle déployable.

### Estimer en points

Un point mesure une **taille relative, jamais une durée**. Personne ne sait dire combien de minutes il met pour aller à la boulangerie, mais tout le monde sait dire si c'est deux fois plus loin que la pharmacie. La taille combine trois dimensions :

- **Volume :** la quantité de travail (huit catégories plutôt que trois).
- **Complexité :** la difficulté technique (un appel d'API connu, ou un format de données à rétro-concevoir).
- **Incertitude :** ce qu'on ignore encore. C'est la dimension dominante en IA, et celle qui justifie les gros chiffres.

**Échelle : 1, 2, 3, 5, 8, 13, 21**, au-delà c'est trop gros et on découpe. Les écarts grandissent parce que plus une chose est grosse, moins on l'estime précisément : il n'existe ni 9 ni 11.

**L'étalon :** l'équipe choisit une story de référence (« afficher la catégorie proposée sur le ticket » = 3 points) et compare tout le reste à elle : deux fois plus gros, c'est 5 ou 8.

### Le planning poker, pas à pas

1. Le Product Owner présente la story et répond aux questions.
2. Chacun choisit une carte sans la montrer.
3. Tous retournent leur carte en même temps.
4. Valeurs proches : on retient la plus élevée, ou on discute brièvement.
5. Forte divergence : le plus bas et le plus haut expliquent leur choix.
6. On revote. Deux tours suffisent ; au troisième, on scinde la story.

Exemple : « enregistrer la correction de l'agent ». Premier tour : 2, 3, 13, 5. Celui qui a mis 13 explique que l'outil de ticketing n'expose aucun point d'entrée pour réécrire la catégorie : il faut passer par un webhook et gérer les rejeux. Celui qui a mis 2 l'ignorait. Second tour : 8, 8, 13, 8. Retenu : 8. Le tour a duré quatre minutes et a fait sortir un obstacle que personne n'aurait vu avant le sprint.

**L'écart est l'information, pas le chiffre.** Quand l'un dit 2 et l'autre 13, l'un des deux a compris autre chose ou connaît un obstacle. Le vote caché et simultané existe contre l'ancrage : si le plus expérimenté annonce 3 à voix haute, tout le monde dira 3.

### Vélocité et capacité

La **vélocité** est le nombre de points terminés par sprint. Quatre règles :

| Règle | Raison |
| --- | --- |
| Ne compter que ce qui est Done | Une story à 90 % vaut 0 point |
| Utiliser la moyenne des 3 derniers sprints | Un sprint isolé n'est pas représentatif |
| Ne jamais comparer deux équipes | Leurs échelles de points ne sont pas les mêmes |
| Ne jamais en faire un objectif | Elle serait gonflée par inflation des estimations |

Calcul de la capacité d'un sprint, pas à pas (exemple du cours) :

1. Vélocités des sprints 1 à 4 : 23, 31, 27, 29. On écarte le sprint 1 (première fois, échelle pas encore stabilisée). Moyenne des trois derniers : (31 + 27 + 29) / 3 = **29 points**.
2. Jours théoriques du sprint 5 : 10 jours × 4 personnes = **40 jours**.
3. Jours réellement disponibles : une personne est absente 3 jours, donc **37 jours**.
4. Capacité = vélocité × jours disponibles / jours théoriques = 29 × 37 / 40 = 26,8.
5. On arrondit vers le bas : **on engage 26 points, pas 29**.

**Au sprint 1, sans historique :** on estime les heures réellement disponibles, puis on ne remplit que **60 %** de ce volume. Le reste absorbe l'imprévu, qui sera massif.

### Prioriser : MoSCoW, puis WSJF

**MoSCoW** trie grossièrement :

| Catégorie | Sens | Règle |
| --- | --- | --- |
| Must | Sans ça, la livraison n'a pas de sens | **60 % de l'effort au plus** |
| Should | Important, mais contournable | - |
| Could | Si le temps le permet | - |
| Won't (cette fois) | Écrit noir sur blanc qu'on ne le fera pas maintenant | La case la plus utile |

**WSJF** départage ce qui reste en Must :

```latex
WSJF = \frac{\text{coût du retard}}{\text{taille}} \qquad \text{coût du retard} = \text{valeur} + \text{criticité dans le temps} + \text{réduction du risque}
```

Méthode : noter chaque story sur les trois composantes (en Fibonacci), les additionner pour obtenir le coût du retard, diviser par la taille en points, puis trier par WSJF décroissant.

| Story | Valeur | Criticité | Risque | Coût du retard | Taille | WSJF |
| --- | --- | --- | --- | --- | --- | --- |
| Spike de faisabilité sur les données | 3 | 8 | 13 | 24 | 3 | 8,0 |
| Baseline par règles | 5 | 5 | 8 | 18 | 3 | 6,0 |
| Classification 3 catégories | 8 | 5 | 5 | 18 | 8 | 2,3 |
| Interface de correction pour les agents | 8 | 3 | 3 | 14 | 13 | 1,1 |
| Suggestion de réponse type | 13 | 2 | 2 | 17 | 21 | 0,8 |

Lecture : la suggestion de réponse a la plus forte valeur métier et arrive dernière ; le spike a la plus faible et passe devant, parce qu'il coûte peu et supprime beaucoup de risque. **Lever l'incertitude d'abord, construire ensuite.**

### Lire un burndown

Le burndown montre les points restants jour après jour pendant le sprint, à côté d'une descente idéale en pointillé. **Ce qui informe, c'est la forme de la courbe, pas l'écart à la diagonale.**

| Forme | Ce qu'elle révèle |
| --- | --- |
| Plateau puis chute | Stories non découpées : tout finit en même temps, donc tout risque de ne pas finir |
| Courbe qui remonte | Du travail a été ajouté en cours de sprint : le Sprint Goal n'est pas protégé |
| Descente trop rapide | L'équipe a sous-engagé, ou surestimé ses stories |
| Descente régulière | Ce qu'on cherche, et qui arrive rarement avant le troisième sprint |

Le burndown est un instrument de l'équipe, pour l'équipe. Affiché dans le bureau du directeur, il devient un objectif et cesse d'informer.

### Ce que le TP attend (grille sur 20)

| Critère | Points | Ce qui est attendu |
| --- | --- | --- |
| Couverture du backlog | 3 | Les 6 familles présentes, RGPD et monitoring compris |
| Qualité des stories | 3 | Format respecté, bénéfice réel, critères testables |
| Découpage vertical | 3 | Aucune story purement technique sans valeur démontrable |
| Usage des spikes | 2 | Les incertitudes sont bornées, pas estimées au hasard |
| Estimation | 3 | Poker réellement mené, écarts exploités, grosses stories découpées |
| Priorisation | 2 | Moins de 60 % de Must, WSJF calculé et discuté |
| Sprint Goal | 2 | Une phrase qui dit pourquoi, pas quoi |
| Definition of Done | 2 | Au moins 3 critères ML, dont la reproductibilité |

## 12. Pièges fréquents et phrases à retenir

### Les confusions à éviter

| On confond | La différence |
| --- | --- |
| Livrable et jalon | Le livrable est un produit qui a une durée ; le jalon est un événement de durée nulle, binaire |
| Charge, durée et délai | Jours-homme de travail ; jours ouvrés pour le faire ; temps calendaire disponible |
| R et A dans la RACI | R exécute (plusieurs possibles) ; A tranche (un seul par ligne) |
| C et I dans la RACI | C donne son avis avant (double sens) ; I est prévenu après (sens unique) |
| Marge totale et marge libre | Retard possible sans retarder le projet ; sans retarder la tâche suivante |
| IPD et IPC | VA / VP mesure le délai ; VA / CR mesure le coût |
| Danger et risque | Le danger existe en permanence ; le risque est la probabilité qu'il cause un préjudice |
| Risque et problème | Le risque n'est pas encore survenu ; le problème, si |
| Compliqué et complexe | Compliqué a une bonne réponse qu'un expert peut trouver ; complexe n'en a pas, on expérimente |
| Référentiel et méthode | Le référentiel dit ce qu'il ne faut pas oublier ; la méthode dit comment faire |
| Scrum Master et chef de projet | Le SM n'a aucune autorité et n'assigne rien ; il protège l'équipe et le cadre |
| Product Owner et client | Le PO représente le client mais fait partie de la Scrum Team |
| Points et jours | Un point est une taille relative, jamais une durée |
| Vélocité et objectif | La vélocité se mesure ; en faire un objectif la détruit |
| Sprint Goal et liste de tâches | L'équipe s'engage sur l'objectif ; la liste n'est qu'une prévision |

### Les phrases à retenir, module par module

**Module 0-1 :**

- Le prédictif fixe le périmètre et ajuste le délai ; l'agile fixe le délai et ajuste le périmètre.
- Une partie prenante oubliée se manifeste toujours, et toujours trop tard.
- Un seul A par ligne de RACI.
- Une WBS décrit des livrables, et sa ligne la plus utile est « hors périmètre ».
- Une estimation sans marge d'erreur n'est pas une estimation.
- En IA, on s'engage sur un effort borné, jamais sur un résultat de modèle.
- Le chemin critique est le seul endroit où accélérer produit un effet.
- Un risque se formule cause → événement → effet, et un registre qu'on ne relit pas ne sert à rien.

**Module 2 :**

- La cascade et le cycle en V restent la référence là où le périmètre est imposé.
- L'apport du V est d'écrire les tests avec la conception, ce qui force des exigences vérifiables.
- Le coût d'une erreur croît avec la phase où on la découvre ; l'agilité avance la découverte, elle ne supprime pas le coût.
- Stacey positionne l'incertitude sur le quoi et sur le comment.
- Compliqué a une bonne réponse, complexe n'en a pas.
- Un projet IA est complexe sur les deux axes : c'est là que le prédictif échoue.
- L'hybride est le cas majoritaire, et le choix se fait partie par partie.

**Module 3 :**

- L'agilité est l'aboutissement de trente ans de tentatives, pas une invention de 2001.
- Le Manifeste énonce des préférences, pas des interdits : rien de ce qui est à droite n'est rejeté.
- « Pas de documentation » et « pas de planification » sont des contresens graves en IA, où la traçabilité fait la reproductibilité.
- Les douze principes tiennent en cinq intentions.
- Le Lean apporte la chasse au gaspillage et le flux tiré, qui donne la limite de travail en cours.
- L'empirisme explique pourquoi l'agilité fonctionne là où le prédictif échoue.
- Un Scrum-but se décide en connaissance de cause, il ne se subit pas.

**Module 4 :**

- Scrum est un cadre, pas une méthode : sans pratiques d'ingénierie, c'est une coquille.
- Le Product Owner est une personne, jamais un comité.
- Le Scrum Master n'a aucune autorité hiérarchique et n'assigne pas de tâches.
- Un sprint engage sur un objectif, pas sur une liste de tâches.
- Sans Definition of Done partagée, pas de transparence, donc pas de Scrum.
- Une story se découpe verticalement : chaque incrément doit être démontrable.
- Ce qui n'est pas estimable devient un spike borné, jamais un chiffre inventé.
- La vélocité se mesure et ne se fixe pas : en faire un objectif la détruit.
- Une story de ML est terminée quand un autre peut reproduire son résultat depuis le dépôt.

### Les formules à savoir

| Formule | Usage |
| --- | --- |
| E = (O + 4M + P) / 6 | Durée attendue (estimation à trois points) |
| σ = (P − O) / 6 | Incertitude ; intervalle annoncé E ± 2σ (95 %) |
| FTO = DTO + durée ; DTA = FTA − durée | Passes avant et arrière du PERT |
| Marge totale = DTA − DTO | Nulle = tâche critique |
| IPD = VA / VP ; IPC = VA / CR | Inférieur à 1 = en retard / plus cher que prévu |
| Criticité = P × I | Rouge 15-25, orange 6-12, vert 1-5 |
| Capacité = vélocité × jours disponibles / jours théoriques | Points à engager, arrondis vers le bas |
| WSJF = (valeur + criticité + risque) / taille | Ordre de priorité des Must |
