C5 = []
def s(t, h): C5.append(('5', t, h.strip()))

s('Kanban : visualiser le flux', """
<p>Kanban n’est pas un cadre de projet : c’est une <b>méthode d’amélioration</b> qui part de ce que l’équipe fait déjà. On ne change ni les rôles ni le processus d’un coup ; on rend le travail visible, puis on l’améliore par petits pas. C’est l’opposé d’une transformation imposée.</p>
<table><tr><th>#</th><th>Pratique</th><th>Concrètement</th></tr>
<tr><td>1</td><td>Visualiser le flux</td><td>Un tableau dont les colonnes sont les étapes réelles, pas les étapes souhaitées</td></tr>
<tr><td>2</td><td>Limiter le travail en cours</td><td>Un nombre maximal de cartes par colonne, affiché et respecté</td></tr>
<tr><td>3</td><td>Gérer le flux</td><td>Mesurer les temps de passage, chercher où le travail attend</td></tr>
<tr><td>4</td><td>Rendre les règles explicites</td><td>Écrire ce qui autorise une carte à passer à la colonne suivante</td></tr>
<tr><td>5</td><td>Boucles de rétroaction</td><td>Un point quotidien devant le tableau, une revue des métriques</td></tr>
<tr><td>6</td><td>S’améliorer collaborativement</td><td>Faire évoluer le système sur la base des mesures, pas des opinions</td></tr></table>
<p><b>Séparer les files des activités.</b> Un tableau à trois colonnes (à faire, en cours, fini) ne montre rien. Un bon tableau distingue les <i>activités</i> (développement, revue de code, test : quelqu’un travaille) des <i>files</i> (prêt pour revue, prêt à tester : le travail attend). La qualité d’un tableau se juge à une chose : montre-t-il où le travail attend ?</p>
<p><b>Lire un tableau.</b> Si la colonne de développement est pleine, la file de revue pleine et la revue de code occupée à moitié, rien ne peut démarrer tant que personne ne relit : le goulot n’est pas le développement, c’est la revue. Sur un tableau de terrain, le ratio temps actif sur temps total dépasse rarement 30 % : un travail passe l’essentiel de sa vie à attendre.</p>
<div class="key">Un bon tableau Kanban sépare les files des activités et montre où le travail attend.</div>
""")

s('Limite de travail en cours et classes de service', """
<p>La <b>limite de travail en cours</b> (WIP) est la pratique la plus contre-intuitive et la plus puissante. Exemple : trois tâches de 5 jours menées ensemble livrent toutes au jour 15 ; menées l’une après l’autre, la première sort au jour 5, la deuxième au jour 10. Même équipe, même charge, même date de fin, mais le client en profite trois fois plus tôt, et si le besoin change au jour 8, une seule tâche est perdue au lieu de trois.</p>
<p><b>Trois effets de la limite.</b> Les blocages deviennent visibles : si la revue est saturée, personne ne peut commencer, et le problème remonte en minutes au lieu de semaines. Le temps de traversée baisse : moins de travail en parallèle, donc moins d’attente par élément (loi de Little). L’entraide devient rationnelle : ne pouvant rien commencer, la seule action utile est d’aider à finir. La limite crée la collaboration.</p>
<p>La résistance classique : « si je ne peux pas commencer autre chose, je vais être inoccupé ». C’est exact, et c’est le but : une autoroute à 100 % d’occupation est un embouteillage. L’occupation des personnes n’est pas le débit du système.</p>
<table><tr><th>Classe de service</th><th>Règle</th><th>Part du WIP</th></tr>
<tr><td>Standard</td><td>Premier entré, premier sorti</td><td>L’essentiel</td></tr>
<tr><td>Date fixe</td><td>Priorisé pour tenir une échéance externe</td><td>Quelques cartes</td></tr>
<tr><td>Urgence</td><td>Passe devant tout, une seule à la fois, couloir réservé</td><td>1 carte maximum</td></tr>
<tr><td>Intangible</td><td>Dette technique, veille, amélioration</td><td>Une part réservée</td></tr></table>
<p>La classe <b>intangible</b> intéresse un projet IA : réentraînement périodique, nettoyage de pipeline, mise à jour de bibliothèque n’ont jamais d’urgence propre. Sans part réservée, ils ne passent jamais.</p>
<div class="key">Limiter le travail en cours augmente le débit : on finit avant de commencer.</div>
""")

s('Métriques de flux et loi de Little', """
<p>Kanban ne mesure ni vélocité ni points : il mesure <b>le temps que met le travail à traverser le système</b>.</p>
<table><tr><th>Métrique</th><th>Définition</th><th>Qui elle intéresse</th></tr>
<tr><td>Lead time</td><td>De la demande du client à la livraison</td><td>Le client : c’est ce qu’il ressent</td></tr>
<tr><td>Cycle time</td><td>De la prise en charge effective à la livraison</td><td>L’équipe : c’est ce qu’elle contrôle</td></tr>
<tr><td>Débit</td><td>Nombre d’éléments livrés par unité de temps</td><td>Le pilotage : c’est la capacité réelle</td></tr></table>
<p>L’écart entre lead time et cycle time est le temps passé en file avant qu’on ne commence. Six semaines de lead time pour trois jours de cycle time signalent un problème d’arrivée des demandes, pas de vitesse d’exécution.</p>
<p><b>Loi de Little : temps de traversée = travail en cours ÷ débit.</b> Avec 20 cartes en cours et 5 livrées par semaine, chaque carte attend 20 ÷ 5 = 4 semaines. Si l’on ramène le travail en cours à 10, on obtient 10 ÷ 5 = 2 semaines, alors que le débit n’a pas bougé : l’équipe ne travaille pas plus vite, mais chaque élément sort deux fois plus tôt. En pratique le débit augmente même, parce que les changements de contexte diminuent. C’est une identité mathématique, pas une opinion de consultant.</p>
<p><b>Diagramme de flux cumulé.</b> L’axe vertical compte le nombre cumulé de cartes, l’axe horizontal le temps. La hauteur verticale entre deux courbes à une date est le travail en cours ; la distance horizontale est le temps de traversée ; la pente de la courbe « terminé » est le débit. Une bande qui s’élargit sans cesse (par exemple « en revue ») désigne le goulot d’étranglement. Bande du haut plate : famine en amont. Bande du bas plate : blocage en aval.</p>
<p><b>Annoncer un percentile, jamais une moyenne.</b> Les temps de traversée suivent des distributions très asymétriques : la moyenne ne décrit personne. « 85 % de nos demandes sont livrées en moins de 12 jours » est vérifiable et engageable.</p>
<div class="key">Temps de traversée = WIP ÷ débit. Réduire le WIP réduit mécaniquement les délais.</div>
""")

s('Scrum ou Kanban : que choisir ?', """
<p>Scrum dit <i>quand</i>, Kanban dit <i>comment le travail circule</i>, XP dit <i>si vous tiendrez</i>. Les trois sont complémentaires.</p>
<table><tr><th>Critère</th><th>Scrum</th><th>Kanban</th></tr>
<tr><td>Rythme</td><td>Itérations de durée fixe</td><td>Flux continu, livraison quand c’est prêt</td></tr>
<tr><td>Rôles</td><td>Trois responsabilités définies</td><td>Aucun rôle imposé</td></tr>
<tr><td>Engagement</td><td>Sur un objectif de sprint</td><td>Aucun engagement périodique</td></tr>
<tr><td>Estimation</td><td>Story points, vélocité</td><td>Optionnelle ; souvent le débit suffit</td></tr>
<tr><td>Changement de priorité</td><td>Entre deux sprints</td><td>À tout moment, sur la file d’attente</td></tr>
<tr><td>Métrique clé</td><td>Vélocité</td><td>Lead time, cycle time, débit</td></tr>
<tr><td>Limite de travail</td><td>Implicite : le contenu du sprint</td><td>Explicite : par colonne</td></tr>
<tr><td>Mise en place</td><td>Changement structurel immédiat</td><td>Évolution progressive de l’existant</td></tr></table>
<table><tr><th>Situation</th><th>Choix</th><th>Pourquoi</th></tr>
<tr><td>Produit, priorités stables sur deux semaines</td><td>Scrum</td><td>La cadence crée le rythme et protège l’équipe</td></tr>
<tr><td>Support, exploitation, demandes imprévisibles</td><td>Kanban</td><td>Un sprint n’a pas de sens quand l’urgence arrive chaque jour</td></tr>
<tr><td>Équipe data, analyses ad hoc</td><td>Kanban</td><td>Le travail arrive en continu, volumes variables</td></tr>
<tr><td>Équipe qui débute en agilité</td><td>Scrum</td><td>La structure aide ; Kanban suppose une discipline non acquise</td></tr>
<tr><td>Organisation réticente au changement</td><td>Kanban</td><td>Il part de l’existant, sans bouleverser les rôles</td></tr>
<tr><td>Projet IA : expérimentation et industrialisation</td><td>Scrumban</td><td>La cadence pour la construction, le flux pour l’exploration</td></tr></table>
<p><b>Attention au mot Scrumban.</b> Un vrai Scrumban est plus exigeant que Scrum, pas moins : il remplace la contrainte de sprint par une contrainte de flux, il ne la supprime pas.</p>
<div class="key">Scrum pour un produit stable, Kanban pour un flux imprévisible, Scrumban pour une équipe ML en production.</div>
""")

s('XP : les pratiques d’ingénierie', """
<p>Scrum ne dit pas comment on écrit le code. Sans pratiques d’ingénierie, la trajectoire est toujours la même : sprints 1 à 3, vélocité élevée et tout le monde est satisfait ; sprints 4 à 8, les régressions apparaissent et une part du temps passe en correction ; sprints 9 à 15, la vélocité chute, chaque changement casse autre chose ; au-delà, l’équipe demande un sprint de refactoring ou une réécriture complète. Personne ne décide jamais de ralentir : la courbe se creuse d’elle-même et devient visible trop tard. La cause n’est pas Scrum, c’est l’absence de filet : livrer toutes les deux semaines sans tests automatisés revient à accumuler de la dette à cadence régulière.</p>
<table><tr><th>Pratique</th><th>Ce qu’elle apporte</th><th>Coût d’adoption</th></tr>
<tr><td>TDD</td><td>Une suite de tests qui autorise le changement sans peur, et une conception guidée par l’usage</td><td>Élevé au début, très rentable ensuite</td></tr>
<tr><td>Intégration continue</td><td>Chacun intègre plusieurs fois par jour ; les conflits restent minuscules</td><td>Faible : de l’outillage</td></tr>
<tr><td>Refactoring permanent</td><td>On améliore la structure en continu plutôt qu’en grande opération</td><td>Nul, s’il est vraiment continu</td></tr>
<tr><td>Conception simple</td><td>Le code le plus simple qui passe les tests, sans anticiper</td><td>Difficile psychologiquement</td></tr>
<tr><td>Pair programming</td><td>Revue permanente, diffusion des connaissances, moins de défauts</td><td>Visible tout de suite, gain à la maintenance</td></tr>
<tr><td>Propriété collective</td><td>N’importe qui modifie n’importe quelle partie : pas de goulot par personne</td><td>Suppose tests et conventions</td></tr>
<tr><td>Rythme soutenable</td><td>Pas d’heures supplémentaires chroniques : la fatigue produit des défauts</td><td>Une décision managériale</td></tr></table>
<p><b>Le cycle TDD :</b> 1. Rouge : écrire un test qui échoue, donc définir l’interface vue par l’appelant. 2. Vert : écrire le code le plus bête qui fait passer ce test, rien de plus. 3. Refactor : améliorer la structure sans toucher au comportement, tests au vert. Puis on recommence, en quelques minutes. Le TDD n’est pas d’abord une technique de test, c’est une technique de conception.</p>
<table><tr><th>Pratique XP</th><th>Équivalent en projet IA</th></tr>
<tr><td>Tests unitaires</td><td>Tests sur les transformations, plus tests sur les données : schéma, plages, valeurs manquantes, doublons</td></tr>
<tr><td>Intégration continue</td><td>Pipeline qui réentraîne et réévalue automatiquement, avec un seuil de performance bloquant</td></tr>
<tr><td>Refactoring</td><td>Passage du notebook exploratoire à du code structuré et testé, dès qu’une piste est retenue</td></tr>
<tr><td>Propriété collective</td><td>Le pipeline est lisible et modifiable par toute l’équipe</td></tr>
<tr><td>Conception simple</td><td>Commencer par la baseline la plus simple qui répond au besoin</td></tr>
<tr><td>Petites livraisons</td><td>Déployer tôt un modèle médiocre mais intégré, plutôt que tard un modèle excellent isolé</td></tr></table>
<p>Les tests sur les données sont le point le plus important et le moins enseigné : un modèle ne plante pas quand la distribution d’entrée change, il continue de prédire, silencieusement et faux.</p>
<div class="key">Sans les pratiques d’ingénierie d’XP, la vélocité s’effondre au bout de quelques mois.</div>
""")

s('Mise à l’échelle et loi de Conway', """
<p>Scrum est conçu pour dix personnes. Quand un produit en mobilise deux cents, la coordination devient le sujet.</p>
<p><b>Loi de Conway (1968) :</b> une organisation produit des systèmes qui reproduisent sa structure de communication. Des équipes découpées par couche technique (front, back, données) obligent une fonctionnalité à traverser trois bandes : deux interfaces à négocier, trois plannings à aligner, et personne ne répond seul du résultat. Des équipes découpées par domaine (tickets, clients, facturation) tiennent chacune leur tranche de bout en bout : aucune interface d’équipe à franchir, et un seul responsable par fonctionnalité. D’où la <b>manœuvre de Conway inversée</b> : organiser les équipes selon l’architecture souhaitée, par domaine fonctionnel.</p>
<table><tr><th>Cadre</th><th>Principe</th><th>Critiques</th></tr>
<tr><td>SAFe</td><td>Équipes groupées en trains de livraison, planification commune trimestrielle, niveaux programme et portefeuille</td><td>Lourd, prescriptif ; accusé de recréer du prédictif sous vocabulaire agile</td></tr>
<tr><td>LeSS</td><td>Scrum étendu au minimum : un seul backlog, un seul PO, plusieurs équipes synchronisées</td><td>Exige une maturité élevée et une vraie réorganisation</td></tr>
<tr><td>Nexus</td><td>Extension officielle pour 3 à 9 équipes, avec une équipe d’intégration</td><td>Ne traite que la coordination technique</td></tr>
<tr><td>Modèle Spotify</td><td>Squads, tribes, chapters et guilds</td><td>Ce n’est pas un cadre</td></tr></table>
<p>Le modèle Spotify décrivait une entreprise en 2012 ; ses propres auteurs ont dit que c’était un instantané et qu’il ne fallait pas le copier.</p>
<p><b>À retenir :</b> la meilleure mise à l’échelle est celle qu’on évite (deux équipes autonomes sur des domaines séparés valent mieux que six équipes coordonnées par des cérémonies) ; les dépendances sont le vrai coût (tout cadre de mise à l’échelle est une machine à gérer les dépendances, mieux vaut les supprimer par le découpage) ; architecture et organisation vont ensemble (on ne décide pas de l’une sans l’autre).</p>
<div class="key">La meilleure mise à l’échelle est celle qu’on évite : ce sont les dépendances qui coûtent.</div>
""")
