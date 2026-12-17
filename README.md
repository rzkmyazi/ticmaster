# TIC MASTER — Plateforme éducative TIC

**Aupairworld MADA**

> 🌐 **Application en ligne : <https://ticmaster.onrender.com>** — V2.4
> 🇲🇬 Seconde adresse : <https://aupairworldmada.pythonanywhere.com> — V2.4
> Dépôt : <https://github.com/rzkmyazi/ticmaster> — code source figé à la V2.2 (jeton à renouveler)
> 📘 **Trois interfaces réellement distinctes** → [`docs/V2.3-INTERFACES.md`](docs/V2.3-INTERFACES.md)
> 📗 **Matières et choix des cours** → [`docs/V2.4-MATIERES.md`](docs/V2.4-MATIERES.md)


Application web **réellement fonctionnelle** (pas une maquette) de formation aux Technologies de
l'Information et de la Communication : cours, exercices corrigés, examens trimestriels surveillés,
battles de connaissances et messagerie interne, avec une administration complète.

> **Aucune inscription publique.** Les comptes sont créés exclusivement par l'administration.
> Le premier super administrateur est créé par une procédure d'installation en ligne de commande.

---

## 1. Fonctionnalités

| Domaine | Détail |
|---|---|
| **Parcours d'allemand A2.1 « Leben in Deutschland » (V3.6 build 1.062.0)** | Nouvel espace `/allemagne/a2` : les **14 unités** de *Pluspunkt Deutsch* (Teilband 1), **4 stations** de révision et **HÖREN UND AUSSPRACHE** — soit **19 modules · 57 leçons · 304 exercices · 19 évaluations**, **16 formats** d'exercice par module et **3 paliers** (découverte, entraînement, consolidation). Les deux espaces restent **strictement séparés** — **LEÇON** (`/allemagne/a2/lecons`, théorie, tableaux, vocabulaire, dialogues traduits, aucune question) et **EXERCICE** (`/allemagne/a2/exercices`, correction expliquée, historique, favoris). La correction est calculée **côté serveur** : les bonnes réponses ne descendent qu'après l'envoi. **Accès réservé au niveau A2** — un compte A1, B1 ou B2 reçoit **403** sur toutes les pages et toutes les API, même par URL directe, et ne voit pas la carte d'entrée dans « Mes cours d'allemand » ; administrateurs et autorisations exceptionnelles conservés. Tables propres `a2_*`, chargeur **idempotent** et **non destructeur** (aucune progression touchée, aucune leçon supprimée, ancien contenu archivé dans `a2_versions`). **90 tests** dédiés ; espace allemand, sept rôles : **281 tests** verts. Détail : [`docs/A2-1.062.0.md`](docs/A2-1.062.0.md) |
| **Authentification** | Connexion par **identifiant, e-mail, pseudo ou nom complet** (majuscules et espaces sans importance), mot de passe haché **Argon2id**, sessions serveur révocables, verrouillage anti-force brute (compte + IP), messages neutres, changement de mot de passe forcé à la première connexion, mot de passe oublié validé par le super administrateur. Les comptes sont créés par l'administration : identifiant lisible tiré du nom (`prenom.nom`), mot de passe temporaire affiché une seule fois avec bouton de copie |
| **Rôles** | Trois rôles seulement : **Super Admin**, **Admin**, **Élève** — permissions vérifiées **côté serveur** à chaque requête |
| **Espace professeur** | Le super administrateur est **professeur** : il ne suit ni cours ni exercice d'élève (`/cours`, `/exercices`, `/examens`, `/resultats`, `/espace` le renvoient vers son espace). Il gère ceux des élèves : *Mes cours*, *Mes exercices*, *Ressources*, *Notes*, *Statistiques* |
| **Photo de profil** | Envoi depuis la galerie du téléphone ; l'image est **conservée dans la base** en plus du fichier — elle survit aux redéploiements et, si elle manque, les **initiales** sont dessinées à la place (jamais d'image cassée) |
| **Dossier scolaire** | À l'inscription d'un élève : **nom, prénom, pseudo, nom d'utilisateur du site, numéro en classe, niveau d'étude, sexe (garçon/fille), groupe 1 à 3 modifiable**. Filtres par niveau et par groupe, tri par numéro, export CSV, fiche de suivi |
| **Administration** | CRUD utilisateurs (identifiant unique, mot de passe temporaire affiché une seule fois, rôle, activation/suspension/désactivation, dates de création et de dernière connexion, recherche/filtres/tri, suppression avec confirmation, révocation de sessions), export CSV, journal d'audit, statistiques et graphiques |
| **Contenus** | 12 modules, 36 leçons (Markdown sécurisé, images, documents, vidéos), 6 catégories, ressources téléchargeables, exercices et examens à choix unique avec correction et explication |
| **Examens** | 3 examens trimestriels (T1, T2, T3) ; sortie d'onglet, perte de focus, sortie du plein écran, navigation hors examen ou coupure de battement de cœur ⇒ **élimination enregistrée** ; réaffectation réservée au **super administrateur**, sanction strictement individuelle |
| **Battle** | Battle **solo** (nom = nom de l'utilisateur) et **en groupe** (nom modifiable), code de salle, questions chronométrées, classement en direct, correction commentée. **La question suivante part dès que tout le monde a répondu** (20 s maximum). **Chaque demande déposée par un élève reste en attente** : seuls l'**ADMIN** et le **SUPER ADMIN** peuvent l'accepter ou la refuser (`/admin/battles`) — l'élève est prévenu aussitôt. |
| **Réseau social** | Fil d'actualité dans *Mon profil* : publication de texte et de photos (PNG, JPG, GIF, WEBP), **5 réactions emoji** (❤️ J'aime, 😂 Rire, 👊 Bravo, 😠 Colère, 😢 Triste — une seule par personne, modifiable), commentaires, suppression de ses propres publications (modération possible par l'administration) |
| **Conservation** | Durée paramétrable dans *Paramètres* : **illimitée par défaut** (`0`), aucune suppression automatique |
| **Messages transférés** | Sous chaque message, « Transférer » l'envoie vers le salon général, une classe (professeur) ou une conversation privée ; l'**auteur d'origine** reste affiché. États d'un message privé : **Envoyé → Reçu → Lu**. |
| **Messagerie** | Salon général, **messages de classe** (toute la classe, un niveau ou un groupe d'un coup, avec **accusés de lecture**) et conversations privées ; l'élève lit les messages de classe et répond en privé au professeur ; supervision intégrale par le **super administrateur** dans l'onglet « Messages des Utilisateurs » (icône rose à contour) |
| **Onglet Message — messagerie moderne (V3.6 build 1.033.0)** | Ajouts, sans rien retirer de l'existant. **Séparateurs de date** (« Aujourd'hui », « Hier », puis la date) : 120 messages d'affilée n'indiquaient plus où finissait la conversation de la veille. **Regroupement** des messages consécutifs d'une même personne (photo et nom une seule fois, au-delà de cinq minutes ou dès qu'il y a une citation on repasse en affichage complet). **Réponse citée** : on répond à un message précis, la bulle envoyée porte la citation, un clic dessus ramène à l'original — avec un garde-fou : une citation ne peut viser qu'un message **du même salon**, sinon elle aurait fait apparaître l'auteur et le début d'une conversation privée. **Recherche dans la conversation** (la barre du haut ne filtrait que les salons) : surlignage, compteur « n / N », navigation au clavier. **Visionneuse d'image** : l'image s'agrandit dans la page au lieu d'ouvrir un onglet, Échap pour fermer. **Actions par message** : répondre, copier, transférer. Une seule colonne ajoutée (`messages.reply_to_id`, nullable, migration idempotente vérifiée sans perte). Peau crème/mandarine inchangée, **0 violation d'accessibilité** (axe, WCAG 2.1 AA) sur bureau et téléphone. **951 tests** verts. Détail : [`docs/MESSAGERIE-1.033.md`](docs/MESSAGERIE-1.033.md) |
| **Onglet Message — bugs et finitions (V3.6 build 1.032.0)** | Audit de la messagerie sur instance isolée. **BUG BLOQUANT corrigé** : la touche **Entrée ne fonctionnait qu'une fois par visite** — `app.js` désactive le bouton de soumission de tous les formulaires pendant 9 s après envoi, en supposant un rechargement de page ; la messagerie envoyant en Ajax, le bouton restait grisé et le navigateur refusait alors la soumission implicite par Entrée. Silencieux : aucun message ne partait, sans aucune erreur affichée. **BUG mobile corrigé** : la zone de saisie tombait à **959 px pour une fenêtre de 844 px**, il fallait faire défiler toute la page pour retrouver son message ; le composeur est désormais fixé au-dessus de la barre d'onglets **et le fil s'arrête juste au-dessus de lui** (hauteur mesurée à l'écran) ; sur très petit téléphone, les bandeaux redondants s'effacent au profit des messages. **Ce qui manquait** : les messages au-delà des 120 derniers étaient **inaccessibles** (nouveau paramètre `before` + bouton « Voir les messages plus anciens », sans doublon et sans perdre la position de lecture) ; brouillon **conservé par conversation** ; bouton **« N nouveaux messages »** quand on relit plus haut ; **compteur de caractères** à l'approche de 2 000. Sept contrôles de sécurité passés **sans défaut** (cloisonnement des conversations privées, pièces jointes, XSS, salons de classe). **13 tests** nouveaux, **940 tests** verts. Détail : [`docs/MESSAGERIE-1.032.md`](docs/MESSAGERIE-1.032.md) |
| **Accessibilité de tout le site (V3.6 build 1.031.0)** | Audit **axe-core 4.10.2** (WCAG 2.0/2.1 A et AA) sur **106 pages** en production : **787 violations corrigées, 0 restante** (contrôle complémentaire sur **Render** : 27 pages, 0 violation). Les **cartes de session terminées** étaient voilées par une `opacity` appliquée à toute la carte — le texte se mêlait au fond crème et tombait à **3,72:1**, soit **192 textes** illisibles sur une page de 160 sessions ; l'état reste signalé par la bordure colorée et un fond légèrement teinté. `.badge--danger` était la **seule** variante de badge sans correctif de thème clair (**1,55:1**, « Révoquée », « Éliminé »). Le raccourci **`Ctrl K`** tombait à 2,54:1 sur **toutes** les pages. Le champ de fichier de la messagerie n'avait **aucune étiquette**, **41 liens** réduits à une icône n'avaient **aucun nom accessible**, la barre de filtres des sessions portait un `role="tablist"` **invalide**, et l'aperçu de bannière ajoutait un **second `<h1>`**. Trois contrastes supplémentaires trouvés au second passage (jours vides de l'emploi du temps, pastille de notification active, libellé « Sans niveau »). Un **faux positif** a été écarté après vérification : les 28 « violations » de `/examens` venaient de l'animation d'apparition, pas du site. **20 tests** nouveaux, **927 tests** verts. Détail : [`docs/ACCESSIBILITE-WCAG-1.031.md`](docs/ACCESSIBILITE-WCAG-1.031.md) |
| **Interface élève — accessibilité et suivi (V3.6 build 1.030.0)** | Audit mesuré des **20 pages** de l'espace élève (Playwright, 390 px et 320 px) : aucune page cassée, **0 px de débordement**, mais trois manques réels corrigés. **Titre de page** : le titre de la barre supérieure était un `<span>` — **aucune page n'avait de `<h1>`**, donc pas de bannière de niveau 1 pour un lecteur d'écran (WCAG 1.3.1 et 2.4.6) ; c'est désormais un `<h1>`, avec les en-têtes de section repassés en `<h2>` pour qu'il en reste **exactement un par page**. **Cibles tactiles** : les boutons « transférer » et « réagir » des messages tombaient à **22 × 20 px** (240 boutons sous le minimum), le lien « Ouvrir le cours » et le nom de l'auteur à **19 px** — portés à **24 px minimum** (28 px au doigt), conformément à WCAG 2.2 AA. **Suivi du travail** : la liste des exercices affiche maintenant l'état réel de chacun — **En cours (Reprendre)**, **Réussi**, **À refaire**, **Jamais fait** ; la dernière tentative était calculée côté serveur mais jamais affichée, si bien qu'une évaluation commencée puis quittée semblait perdue. **24 tests** nouveaux, **906 tests** verts. Détail : [`docs/AMELIORATIONS-ELEVE-1.030.md`](docs/AMELIORATIONS-ELEVE-1.030.md) |
| **Audit des trois rôles (V3.6 build 1.029.0)** | Un tour complet des trois interfaces — **90 pages × 3 rôles** crawlées, **0 page cassée** — a mis au jour un défaut de confidentialité et plusieurs manques de cohérence. **Confidentialité** : un professeur voyait, dans « Utilisateurs connectés » et « Historique des connexions », les sessions du **fondateur** (appareil, adresse IP, activité) alors que la règle de révocation du même module lui interdit déjà d'y toucher ; il ne voit désormais **que les comptes élèves**, le fondateur voit tout — liste, compteurs et rafraîchissement en direct suivent le même périmètre. **Menus** : « Emploi du temps » entre dans le menu de l'élève (la page et son export `.ics` existaient sans entrée), la feuille mobile reçoit le calendrier et les actualités, le doublon « Utilisateurs en ligne » du menu professeur disparaît, et « Paramètres » (affichage, notifications, sécurité) redevient accessible aux professeurs et au fondateur. **Travail quotidien** : nouvelle carte « **Copies à corriger** » sur le tableau de bord — nombre réel de rendus non notés, dans le périmètre du rôle (ses cours, ou tout l'établissement pour le fondateur). **10 tests** nouveaux, **882 tests** verts, aucune table ni migration. Détail : [`docs/AUDIT-ROLES-1.029.md`](docs/AUDIT-ROLES-1.029.md) |
| **Diagnostic pédagogique et remédiation (V3.6 build 1.028.0)** | La plateforme ne se contente plus de noter : elle **explique et remédie**, avec les réponses déjà enregistrées et **aucune table nouvelle**. **Élève** (`/ma-progression`) : une carte « **Ce que je dois revoir** » donne **trois gestes concrets** — refaire l'exercice échoué le plus récent (avec son score réel), relire le cours de plus faible moyenne, lire la prochaine leçon non lue — puis un dépliant « **N questions à revoir, avec la correction** » reprenant l'explication saisie par le professeur. **Professeur et fondateur** (`/admin/statistiques`) : « **Notions que la classe ne comprend pas** » (questions triées par taux d'échec réel, nombre d'élèves, module, seuil de 3 réponses minimum affiché) et « **À relancer : plus de 14 jours sans venir** » (décrochage mesuré sur la dernière trace d'activité, complémentaire du bloc « Élèves à soutenir » qui regarde la moyenne). **Périmètre serveur** : un professeur ne voit que **ses** cours (`modules.created_by`), un élève que **ses** réponses. **Aucune donnée inventée** : sans mesure le bloc le dit ; **aucune écriture en base**, aucune note modifiée. **0 px de débordement**, **873 tests** verts, archive de release **sans aucun secret** (contrôlée automatiquement). Détail : [`docs/PHASE-DIAGNOSTIC-PEDAGOGIQUE-1.028.md`](docs/PHASE-DIAGNOSTIC-PEDAGOGIQUE-1.028.md) |
| **Toutes les sessions : accords, contrastes, travail du prof (V3.6 build 1.027.0)** | Les quatre sessions gagnent la même qualité de lecture et la même ergonomie. **Accords** : plus aucun « (s) » ni « (x) » — « 1 élève » / « 2 élèves », « 0 session » / « 1 session », partout, par un filtre Jinja unique. **Contrastes** : les textes sous WCAG AA remontent à **4,5:1** (encre douce `#665c50`, accent `#a34d07`, vert `#065f46`) **sans toucher aux aplats, aux boutons ni aux icônes**, et **toutes** les cibles tactiles atteignent **24 px** (croix de catégorie comprise). **Barre mobile du personnel** : professeur et fondateur obtiennent les **5 onglets** de l'élève — Accueil · Élèves · [Admins] · **Devoirs** (avec **pastille** des copies à noter) · **Plus** — et une feuille « Mon espace de travail » qui rassemble notes, bulletins, cours, annonces, emploi du temps, messages, présence, statistiques, battles, journal, paramètres et profil ; **une seule** déconnexion. **Poste de pilotage du fondateur** : `/tableau-de-bord-creatif` ne montre plus XP, niveau, série ni défi d'élève mais les **chiffres réels** — élèves, professeurs, présences, copies à noter, sessions ouvertes, contenus publiés, derniers comptes créés — et le professeur y voit **ses** cours et **ses** copies. **0 px de débordement**, **867 tests** verts. Détail : [`docs/PHASE-TOUTES-SESSIONS-1.027.md`](docs/PHASE-TOUTES-SESSIONS-1.027.md) |
| **Espace élève : ce qui reste à faire (V3.6 build 1.026.0)** | L'accueil de l'élève répond d'abord à une question : **« qu'est-ce que je fais maintenant ? »**. Une carte unique met en tête **le devoir le plus urgent**, sinon **le cours à reprendre**, sinon **le premier pas**, et n'affiche **« Parcours terminé »** que lorsque **tout est réellement terminé** (avant, un élève qui n'avait rien commencé lisait « Programme terminé ! »). Les devoirs arrivent dans leur propre carte (badges **En retard** / **À rendre** / **Rendu, en attente de note**), suivis de la progression, des derniers résultats, des matières et des cours à reprendre ; la colonne latérale réunit moyenne, devoirs à rendre, emploi du temps, annonces, Battle, Messages et présence. **Barre mobile repensée** : 5 onglets — Accueil · Cours · **Devoirs** · Exercices · **Plus** — avec **pastille** du nombre de devoirs à rendre et une feuille « Plus » qui garde **toutes** les autres sections (bulletin, Battle, messages, classement, progression, résultats, examens, bibliothèque, annonces, profil, paramètres, déconnexion). **Contrastes** : les textes sous WCAG AA remontent à **4,5:1 minimum** (accent `#a34d07`, encre douce `#665c50`, ambre des rangs `#92400e`) **sans toucher aux aplats, aux boutons ni aux icônes**, et les **cibles tactiles** atteignent 24 px. **0 px de débordement** de 320 à 1440 px, **0 écart de contraste** sur 14 pages × 2 formats. Labellisé **863 tests** verts. Détail : [`docs/PHASE-ESPACE-ELEVE-1.026.md`](docs/PHASE-ESPACE-ELEVE-1.026.md) |
| **Connexion sur la photographie officielle (V3.6 build 1.025.0)** | La **photographie fournie par le fondateur** (étudiante devant le bâtiment TIC MASTER) devient la page de connexion **et la page d'accueil** : logo, vagues et signature conservés, **icônes sociales supprimées sans remplacement**. Le panneau dessiné dans l'image n'est pas effacé : il est **recouvert** par un verre bleu nuit (`backdrop-filter`), sur lequel vivent de **vrais composants HTML** — identifiant, mot de passe + bouton **œil**, « Se souvenir de moi », « Mot de passe oublié ? ». **Bouton SE CONNECTER** : dégradé bleu électrique → cyan, bordure lumineuse, **pulsation continue**, **reflets qui le traversent**, agrandissement au survol, enfoncement au clic, « Connexion en cours… » pendant l'envoi. **Deux compositions distinctes** : téléphone (photo plein écran, panneau en bas, visage visible, cibles ≥ 44 px) et ordinateur (photo à droite en cadrage dédié, panneau vitré à gauche) — ce n'est **pas** la version mobile étirée. **0 px de débordement** de 320 à 1440 px. La **bannière personnalisée** n'est pas supprimée : elle est servie par `/decouvrir`. Authentification, sessions, rôles et redirections **inchangés**. Labellisé **860 tests** verts, **50/50** contrôles navigateur, **20/20** contrôles de connexion. Détail : [`docs/PHASE-CONNEXION.md`](docs/PHASE-CONNEXION.md#18-la-photographie-devient-la-page-de-connexion-build-10250) |
| **Connexion premium sur affiches (V3.6 build 1.024.1)** | La page de connexion **et la page d'accueil** prennent pour décor **les deux affiches officielles du propriétaire** : l'affiche **paysage** occupe tout l'écran de `/auth/connexion` sur ordinateur, l'affiche **portrait** sur téléphone et tablette — jamais déformées (le cadre reprend leur rapport exact), jamais remplacées par une illustration générée ; l'accueil affiche **la découpe exacte du panneau** (sceau, « Connexion », pastilles, bouton) dans la carte de connexion. Les champs sont de **vrais éléments HTML** posés en pourcentage de l'image : ils tombent pile sur les pastilles dessinées et les recouvrent, sans double formulaire. « Connexion sécurisée (HTTPS) » devient **« Votre espace, votre réussite »** avec sa médaille ; le bouton HTML garde la lueur cyan, l'animation de survol, l'**indicateur de chargement** et le blocage des doubles envois. Erreur de connexion : bandeau `role="alert"`, sans détail technique. L'authentification, les sessions, les rôles et la redirection par rôle **n'ont pas été touchés**. **9 tests** dédiés, **852 tests** verts, **0 px de débordement** de 320 à 1920 px. Détail : [`docs/PHASE-CONNEXION.md`](docs/PHASE-CONNEXION.md) |
| **Pages de bienvenue premium (V3.6 build 1.022.0)** | Après la connexion, chacun découvre **son affiche** en grand : *Chers Étudiants* pour l'élève, *Chers Professeurs* pour l'enseignant, *Chers Super Administrateur* pour le fondateur — les trois visuels fournis par le propriétaire, **jamais retouchés** et **jamais mélangés** (le rôle est lu côté serveur, pas dans l'URL). Le bouton **« Continuer »** est posé sur la pastille déjà dessinée dans l'image, aux coordonnées mesurées au pixel pour chaque affiche : mêmes proportions, même arrondi, lueur au survol, appui qui enfonce la touche, flèche qui glisse. Rien d'autre à l'écran — ni en-tête, ni menu, ni pied de page. L'affiche garde **son ratio exact** (aucun étirement, aucun rognage) et se charge en **WebP 720 px sur téléphone** (112–127 Ko) avec repli JPEG et repli texte si l'image manque. Redirection **bornée au rôle** : un élève ne peut pas être déposé dans `/admin/…`. **22 tests** dédiés, **835 tests** verts, **0 px de débordement** de 320 à 1440 px. Détail : [`docs/PHASE-BIENVENUE.md`](docs/PHASE-BIENVENUE.md) |
| **Notifications** | Cloche en temps réel, panneau déroulant, bannière discrète, historique **filtrable par type** (messages, battles, annonces, notes, compte, système), bouton **Vider les lues** |
| **Présence** | Utilisateurs en ligne (contour vert) / inactifs (contour rouge) dans l'onglet dédié |
| **Connexions simultanées** | Plusieurs personnes (et plusieurs comptes) **en même temps** depuis téléphones, ordinateurs ou navigateurs différents : chaque connexion possède **sa propre session serveur** — une nouvelle connexion ne déconnecte **jamais** quelqu'un d'autre. Le même compte peut rester connecté sur plusieurs appareils, dans la limite choisie par l'**administrateur** (*illimité* par défaut, 1 à 10). Limite anti-force brute **par échecs seulement** : une classe entière derrière la même box peut se connecter. |
| **Audit V2.1** | Cinq états de session (en ligne / inactive / expirée / révoquée / courante), détection d'appareil refondue (Android 13 · Chrome, iPhone · Safari, Windows 10 · Edge, Linux · Firefox, macOS · Safari, scripts identifiés comme tels), filtres et actions d'administration, **historique des connexions**, durée de connexion et rétention réglables, nettoyage automatique horaire, test de charge **400 sessions / 400 réussites**. Rapport : [`docs/AUDIT-V2.1.md`](docs/AUDIT-V2.1.md) |
| **Surveillance des sessions** | Page **Utilisateurs connectés** (`/admin/sessions`, administrateur et super administrateur) : personne, **appareil** (« Android · Chrome », « iPhone · Safari », …), heure de connexion, dernière activité, IP, état, recherche/filtre et **fermeture individuelle** ; carte vivante « Qui est connecté maintenant » sur le tableau de bord (rafraîchissement toutes les 20 s) ; bouton **Déverrouiller** un compte bloqué ; déconnexion globale d'un compte sans le suspendre |
| **Matières (V2.4)** | Après connexion, l'élève **choisit ses cours** parmi cinq matières : **TIC, Histoire-Géographie, EPS, Anglais, Philosophie**. Onglets de matières dans `/cours`, cartes d'avancement par matière sur l'accueil. Le fondateur crée les matières et les cours dans **Ajout des cours** (`/admin/cours/ajouter`) ; les professeurs y rangent leurs modules. Masquer une matière la retire de l'espace élève **sans rien supprimer**. Détail : [`docs/V2.4-MATIERES.md`](docs/V2.4-MATIERES.md) |
| **Catégories par matière (V2.8)** | Chaque matière a **ses** catégories : Histoire / Géographie / Cartographie (Histoire-Géographie), Athlétisme / Sports collectifs (EPS), Grammaire / Vocabulaire (Anglais), Biologie / Écologie (SVT)… 27 catégories installées au premier démarrage. Dans « Mes cours », les pastilles et la liste déroulante ne montrent que celles de la matière consultée. **Professeur et fondateur ajoutent une catégorie** ; seul le fondateur peut la retirer (les cours sont conservés). Détail : [`docs/V2.8-CATEGORIES.md`](docs/V2.8-CATEGORIES.md) |
| **Capture d'écran (V2.9)** | Dans *Paramètres*, un onglet **Capture d'écran** offre **deux interrupteurs indépendants** : **administrateurs** (professeurs et fondateur) et **utilisateurs (élèves)**. Activé, le site gêne la copie, le menu contextuel, l'impression, la touche Impr. écran et masque l'écran dès que la page passe en arrière-plan ; un **filigrane nominatif horodaté** trace chaque page. Le bulletin et les listes de classe **restent imprimables** (feuille blanche, encre sombre). Chaque changement est inscrit au journal d'audit (`settings.capture_guard`). Détail : [`docs/V2.9-CAPTURE-BULLETIN.md`](docs/V2.9-CAPTURE-BULLETIN.md) |
| **Cours par professeur (V3.0)** | Chaque **professeur** (administrateur) ne voit et ne modifie **que ses propres cours** : modules, leçons, ressources, exercices, examens, progression et **résultats de ses élèves calculés sur ses seuls cours**. Un professeur de SVT ne voit pas les cours d'EPS : la fiche répond **403** côté serveur et le refus est tracé. Le **fondateur** voit tout et confie un cours (fiche du cours, champ « Professeur responsable ») ou **toute une matière d'un geste** (*Gestion des cours → Confier des cours à un professeur*). Détail : [`docs/V3.0-COURS-PROFESSEURS.md`](docs/V3.0-COURS-PROFESSEURS.md) |
| **Sauvegarde restaurable (V3.6 build 1.005.9)** | Sortie de secours du projet, écrite après l'audit du 8/11/2026 : la base gratuite Render **expire le 27/11/2026** et l'hébergeur ne fournit **ni sauvegarde ni restauration** sur cette offre (`/backups` → 404, `/recovery` → `NOT_AVAILABLE`). Un export `.json.gz` contient désormais **toutes** les tables, octets binaires compris (avatars, médias des publications, images des univers — tous stockés en base, ils survivent aux déploiements). La restauration gère le **cycle de clés étrangères** `users ↔ subjects` sans jamais désactiver les contraintes : mesuré sur la base locale, **32 868 lignes restaurées, 0 violation**. Purge des journaux prudente : simulation par défaut, plancher de 7 jours, seules les sessions **révoquées** sont supprimées. Accessible en **Administration → Sauvegardes** (super administrateur) et en ligne de commande (`seed.py sauvegarde / restaurer / purger`). **17 tests** dédiés. Détail : [`docs/V3.6-P0-SAUVERGARDE.md`](docs/V3.6-P0-SAUVERGARDE.md) |
| **Actualités 2.1 (V3.6 build 1.005.8)** | **Défaut corrigé à la racine** : la palette de réactions était ancrée sur le bouton « J'aime » (un tiers de la barre), elle sortait donc de la carte sur téléphone. Elle est désormais **centrée sur la barre d'actions**, bornée par la largeur de la carte (`max-width: 100 %`, repli sur deux lignes à 320 px), avec des boutons de `clamp(36px…)` — jamais de `overflow-x: hidden` pour masquer le problème. **Sept réactions** : 👍 J'aime, ❤️ J'adore, 😂 Haha, 😢 Triste, 😮 Waouh, 👏 Bravo, 😡 Colère (les anciennes `fist`/`party` restent lisibles : aucune donnée perdue). **Commentaires compacts** : bulle resserrée, actions secondaires sur une ligne (date · Réagir · Répondre · Modifier · Supprimer), indentation **plafonnée** (une réponse de 4ᵉ niveau garde 218 px de large à 390 px), deux réponses visibles puis « Voir les N réponses » et **« Réduire les réponses »**. **Zone de saisie moderne** : champ qui grandit jusqu'à 132 px, envoi avec état d'attente et anti-double clic, `Entrée` envoie / `Maj+Entrée` va à la ligne, insertion **sans rechargement**. Mesuré en vrai navigateur : **0 px de débordement** à 320, 360, 375, 390, 430 et 1440 px, palette toujours dans la carte. **20 tests** dédiés, **617 tests** verts. Détail : [`docs/V3.6-ACTUALITES-2.1.md`](docs/V3.6-ACTUALITES-2.1.md) |
| **Bannière d'accueil (V3.6 build 1.005.7)** | Le fondateur change **lui-même** la grande image sous la barre de navigation : **SUPER ADMIN → Gestion des images → Téléverser une image**, glisser pour **recadrer** (cadrage distinct **ordinateur / téléphone**), **Prévisualiser**, **Publier les modifications**, **Restaurer l'image précédente**. Rien ne change pour les visiteurs avant la publication : l'image et les réglages restent en **brouillon**. **Images stockées en PostgreSQL** (table `hero_images`) — jamais dans le disque temporaire de Render —, l'image précédente est **archivée** et restaurable, dédoublonnage par empreinte, largeur ramenée à 2200 px, WebP qualité 84 (Pillow facultatif, repli sans perte). Personnalisation : titre, sous-titre, bouton, couleur, position, superposition sombre/dégradé, hauteurs ordinateur et téléphone, **activation/désactivation** — image seule possible. Sécurité : accès **403** pour élève et professeur, CSRF, type vérifié sur le **contenu réel**, extension et nom nettoyés, 8 Mo max, brouillon jamais public (`no-store`). **Aucun débordement horizontal** (mesuré : 0 px en 1440 et Pixel 5), `prefers-reduced-motion` respecté. **26 tests** dédiés, **597 tests** verts. Détail : [`docs/V3.6-BANNIERE-ACCUEIL.md`](docs/V3.6-BANNIERE-ACCUEIL.md) |
| **Salons et secrets (V3.6 build 1.005.6)** | **Correctif réel** : un salon de discussion dépassant **120 messages** s'ouvrait sur son **tout début** — la conversation affichait les messages les plus anciens et les nouveaux restaient invisibles. La fenêtre prend désormais les **120 messages les plus récents**, dans l'ordre chronologique ; le rafraîchissement incrémental ne change pas. Défaut trouvé par une vérification devenue rouge, cause identifiée (122 messages en base, limite de 120), corrigé et figé par 5 tests (aucun trou ni doublon entre deux fenêtres). **Hygiène des secrets** : plus aucun mot de passe dans les fichiers versionnés (dépôt public) — `tools/_secrets.py` lit l'environnement puis `.env`, aucun repli en dur, garde-fou automatique. Nouveaux outils : [`reinitialiser_acces.py`](docs/REINITIALISER-ACCES.md) et `sauvegarde_base.py`. **571 tests** verts. |
| **Durcissement — sécurité et performance (V3.6 build 1.005.5)** | Lot A de l'audit `docs/AUDIT-V2.md`. **Limitation de débit** étendue à **21 actions sensibles** (publications 12/10 min, commentaires 40/5 min, réactions 120/min, signalements, stories, exercices, examens, profil) : au-delà du plafond, réponse **429** avec `Retry-After`, **aucune écriture en base** et trace au journal d'audit. **Rafraîchissement adaptatif** : notifications 25 s → **2 min** et messages 4 s → 30 s quand l'onglet est caché, **reprise instantanée** au retour (mesuré : 0 sondage en 55 s onglet caché). **Ressources statiques empreintées** (`?v=<build>`) servies avec un cache **immuable d'un an** ; pages HTML toujours en `no-store`. **Erreurs 500 référencées** (`X-Erreur-Ref` + journal), `/sante` annonce la version servie, images de liste en `loading="lazy"`. **564 tests** verts, `verify.py` **554 ✔** en local, recette navigateur 8/8. Détail : [`docs/V3.6-DURCISSEMENT.md`](docs/V3.6-DURCISSEMENT.md) |
| **Événements visuels — GLOBAL THEME EVENTS (V3.6 build 1.005.4)** | Le fondateur transforme **temporairement l'apparence de toute la plateforme** en activant un **univers graphique** : 🚀 Futuristic, 🎌 Manga, 🎮 Gaming, 🌌 Galaxy, 🎃 Halloween, 🎄 Christmas, 🏆 Legend — et peut en **créer d'autres**. Aucune page n'est dupliquée : les **jetons CSS** du design system sont remplacés sur `<html>`, donc accueil, connexion, cours, exercices, bulletins, battle, messages, actualités, profil, administration, menus, modales, boutons, champs et **interface d'examen** adoptent l'univers d'un coup. **Activer / Désactiver / Prévisualiser / Personnaliser** ; **programmation par l'horloge du serveur** (heure de Madagascar, ex. MANGA du 10/11 08:00 au 20/11 23:59) ; **bandeau** personnalisable ; **image de fond** téléversable (globale ou par univers) avec transparence ; **aperçu en direct** avant activation ; **↩ restauration du thème original sans jamais perdre les réglages** ; **synchronisation des navigateurs en moins de 40 s** sans rechargement. Sécurité **vérifiée côté serveur** : seul le super administrateur peut agir (élève et professeur → 403). Une seule feuille d'effets (~2 Ko) est chargée, `prefers-reduced-motion` respecté. Détail : [`docs/V3.6-EVENEMENTS-VISUELS.md`](docs/V3.6-EVENEMENTS-VISUELS.md) |
| **Commentaires imbriqués (V3.6 build 1.005.3)** | Le fil de discussion devient **compact et lisible** : **2 commentaires** visibles, le reste derrière « **Voir les N autres commentaires** » ; le dépliage ouvre une **liste verticale unique** avec **défilement interne** (`max-height: min(58vh, 420px)`), jamais plusieurs colonnes, et un bouton « **Réduire** ». Les **réponses s'imbriquent sans aucune limite** (publication → commentaire → réponse → sous-réponse → …) avec indentation légère, **ligne verticale discrète** et avatars réduits sur téléphone. **Chargement progressif** : « Voir 5 réponses », « Voir 3 réponses supplémentaires », « Masquer les réponses », position de défilement préservée. « **Répondre à Élève A** » affiche **avatar + nom** et conserve automatiquement les identifiants (membre + commentaire parent) — **jamais de saisie manuelle du nom** ; la réponse est enregistrée **sous sa cible**. **Permissions strictes** : dans ACTUALITÉS, l'administrateur et le super admin ont **exactement les droits d'un élève** ; personne ne peut modifier ni supprimer le contenu d'autrui (contrôle serveur **403** + interface), les autres modules ne changent pas. Le raccourci « Fil d'actualité » du profil est **supprimé**. Base inchangée (`parent_id`, `edited_at`) : **aucune donnée perdue**. Détail : [`docs/V3.6-ACTUALITES.md`](docs/V3.6-ACTUALITES.md) |
| **ACTUALITÉS 2.0 — refonte premium (V3.6 build 1.005.2)** | Le fil devient un vrai réseau social : **trois colonnes** sur ordinateur, fil quasi pleine largeur sur téléphone (panneaux secondaires dans une **feuille « Découvrir »**), **stories en grandes cartes** avec photo de couverture et **lecteur plein écran** (barres de progression, navigation par toucher et balayage, fermeture par glissement, **réponse par message privé**). **Pause par appui prolongé** : une seule horloge, une seule fonction de pause et de reprise, position exacte restituée, **dix répétitions sans blocage**, reprise garantie après perte de focus ou changement d'onglet. Filtre **« Pour vous »** (épinglées → 48 h → popularité réelle → fraîcheur), **compteurs calculés en base**, commentaires et réactions sans rechargement, éditeur adapté au mobile. Le **build** s'affiche dans l'interface (`app/version.py`). Détail : [`docs/V3.6-ACTUALITES.md`](docs/V3.6-ACTUALITES.md) |
| **ACTUALITÉS — réseau social éducatif (V3.6)** | Un véritable espace communautaire : **stories de 24 h**, composeur complet (texte, **plusieurs images**, vidéo, document PDF, lien externe), **8 réactions** 👍❤️😂😮😢👏👊🎉, **commentaires avec réponses**, modification et suppression, **partages** (fil, salon, message privé, lien), **signalements**, profils publics et **notifications réelles**. Côté équipe : **Gestion des actualités** (épingler, masquer, supprimer, suspensions temporaires, statistiques, annonces officielles notifiées). Filtres · Récent · Populaires · Pédagogie · Annonces, défilement infini, mobile et ordinateur. Détail : [`docs/V3.6-ACTUALITES.md`](docs/V3.6-ACTUALITES.md) |
| **Sous-catégories intelligentes et menus déroulants (V3.5)** | Le catalogue est désormais un **explorateur** : deux **menus déroulants** (matière → sous-catégorie) qui tiennent dans l'écran du téléphone, avec **icône** et **nombre réel de cours** dans chaque option, et un rappel des filtres actifs. Les cours se rangent en **groupes repliables** (par matière, puis par sous-catégorie ; « Autres cours » pour ceux qui n'en ont pas). Les **icônes des catégories** passent à un **dessin au trait cohérent** (27 catégories), tandis que l'**emoji** ou l'**image** choisis par le fondateur pour ses propres catégories et matières sont **conservés**. Le **menu latéral** devient **dépliable** : icône, compteur, chevron, section de la page courante toujours ouverte, mémoire du choix. Détail : [`docs/V3.5-SOUS-CATEGORIES.md`](docs/V3.5-SOUS-CATEGORIES.md) |
| **Palette de commandes et fondations modernes (V3.4)** | **`Ctrl`/`⌘ + K`** ouvre, partout, une palette qui cherche d'un coup dans les **pages**, les **cours**, les **leçons** et les **personnes** — les droits sont calculés **sur le serveur** (un élève ne voit ni `/admin`, ni un cours d'un autre niveau, ni un camarade d'une autre classe). Ajouts de la même vague : **retour en haut** discret, **`robots.txt`** et **`sitemap.xml`**, balises **Open Graph / Twitter Card / canonique** avec une **image de partage** 1200 × 630, thème initial aligné sur la **préférence du téléphone** (`prefers-color-scheme`), barre d'onglets mobile plus lisible. Détail : [`docs/V3.4-MODERNISATION.md`](docs/V3.4-MODERNISATION.md) |
| **Message : plus de compteur « Élèves en ligne » (V3.3 build 04)** | Le bandeau « Élèves en ligne » et sa pastille de comptage ont été **supprimés définitivement** de la page Message : ni titre, ni icône, ni chiffre, ni conteneur, ni marges résiduelles — et **aucun remplacement**. Les personnes connectées restent listées (pastille verte sur l'avatar). La barre des salons s'ouvre directement sur **Salon général** ; sur téléphone, la bande horizontale ne laisse **aucun trou** (premier bouton collé au bord). Détail : [`docs/V3.3-BUILD04-SANS-COMPTEUR.md`](docs/V3.3-BUILD04-SANS-COMPTEUR.md) |
| **Pièces jointes et rangement du tiroir (V3.3 build 03)** | Dans le tiroir, **Élèves en ligne** est rangé dans **Communauté**, entre *Messages* et *Annonces*. Le **super admin n'a plus qu'un seul À-propos** (le doublon de « Mon compte » est supprimé). Les **messages privés** acceptent **images, fichiers, GIF animés et cadeaux** ; le **salon général** n'accepte que des **autocollants** (12 emojis) — les refus sont prononcés côté serveur (403). **10 Mo** au plus par pièce jointe ; au-delà de **5 Mo**, la pièce jointe est **effacée définitivement après 1 heure** (le message reste, avec le nom et la taille). Les 8 GIF sont livrés avec le site, sans appel réseau. Détail : [`docs/V3.3-BUILD03-PIECES-JOINTES.md`](docs/V3.3-BUILD03-PIECES-JOINTES.md) |
| **Connexion par identifiant ou pseudo (V3.3 build 02)** | La page de connexion (et le formulaire de l'accueil) accepte **l'identifiant, le pseudo, l'e-mail ou le nom complet**, majuscules indifférentes, accents, espaces, points et tirets ignorés, ordre des mots libre. C'est le **mot de passe** qui désigne la bonne personne : si le pseudo d'un élève est l'identifiant d'un autre — ou si deux élèves ont choisi le même pseudo — chacun entre chez lui avec **son** mot de passe. L'identifiant de connexion reste prioritaire ; deux comptes **différents** qui accepteraient le **même** mot de passe sous la même saisie ne sont jamais ouverts au hasard (« Plusieurs comptes peuvent correspondre… »). Un compte verrouillé ou suspendu reste fermé. Détail : [`docs/V3.3-BUILD02-CONNEXION-PSEUDO.md`](docs/V3.3-BUILD02-CONNEXION-PSEUDO.md) |
| **Messagerie par classe (V3.3 build 01)** | Seuls les élèves d'une **même classe** (même niveau scolaire **et** même groupe) s'écrivent et se voient : la messagerie liste les **élèves en ligne** de sa classe, les autres sont **invisibles** et l'accès à leur conversation répond **403**. Les **professeurs et le fondateur** écrivent à tout le monde (un élève peut toujours répondre à son professeur). Le **salon général** reste **ouvert à tous, sans restriction**, avec des **réactions emoji** sur chaque message (❤️ 😂 👊 😢 😠, une par personne, cliquable pour retirer). Les conversations devenues hors classe sont **masquées, jamais supprimées**. Détail : [`docs/V3.3-BUILD01-MESSAGERIE.md`](docs/V3.3-BUILD01-MESSAGERIE.md) |
| **Finitions visuelles (V3.3 build 01)** | Fond « aurore » très lent, cartes et statistiques réactives au survol, reflet sur les boutons principaux, barre lumineuse sur l'entrée active du menu, bulles de messages animées, pastilles de réaction, composeur collant et flouté, barres de défilement fines — le tout **coupé** pour qui préfère moins d'animations, en mode sombre comme en mode clair. |
| **Niveaux scolaires (V3.3)** | Les trois anciens niveaux (*débutant / intermédiaire / avancé*) sont remplacés par les **niveaux scolaires** : **6ème, 5ème, 4ème, 3ème, 2nde, 1ère, Terminale**, plus **« Tous niveaux »**. Chaque cours appartient à un niveau : un élève **ne trouve ni n'ouvre** les cours des autres niveaux (catalogue, fiche du cours, leçons, exercices, examens, tableau de bord, progression) — l'accès direct par URL répond **403** et le refus est tracé. Le **super administrateur et les administrateurs** attribuent le niveau des élèves, un par un ou **par lots**, depuis le nouvel écran **Niveaux des élèves** (`/admin/niveaux`) ou la fiche de l'élève. Aucune donnée supprimée : un cours créé avant la V3.3 reste **ouvert à tous** tant qu'il n'a pas reçu de niveau scolaire. Détail : [`docs/V3.3-NIVEAUX.md`](docs/V3.3-NIVEAUX.md) |
| **Utilisateurs en ligne (V3.3)** | Sur **chaque personne** de l'onglet *Utilisateurs en ligne*, deux boutons : **Discuter** (conversation privée `dm:`) et **Voir le profil** (fiche publique `/membre/<identifiant>` : photo, nom, rôle, matière du professeur, niveau de l'élève, activité et dernières publications — jamais l'e-mail ni le mot de passe). |
| **Matière du module (V3.2)** | Dans **Modules d'étude → Nouveau module**, un professeur ne choisit plus sa matière : **la matière du module est celle de son rôle** (celle que le fondateur a nommée), et **seules les catégories de cette matière** lui sont proposées. Même règle sur la fiche d'un cours et pour la création d'une catégorie. Le serveur ne se fie pas au formulaire : une matière ou une catégorie étrangère envoyée à la main est **ignorée ou refusée**, et le refus est tracé. Un professeur dont le rôle n'est pas encore nommé reçoit une explication au lieu du formulaire. Le **fondateur** garde le choix complet. Détail : [`docs/V3.2-MODULE-MATIERE.md`](docs/V3.2-MODULE-MATIERE.md) |
| **Rôle des administrateurs (V3.1)** | **Seul le fondateur nomme la matière (le rôle) d'un professeur**, et elle est **obligatoire dès la création** du compte : sans matière, aucun compte administrateur n'est créé. Dès qu'il est nommé, le professeur voit son titre (« **Professeur de SVT** ») sur son tableau de bord et sa fiche. La matière peut être **renommée à tout moment** par le fondateur (*Gestion des administrateurs → Nommer*), éventuellement en lui **confiant les cours de cette matière** en un geste. Un professeur ne peut ni choisir sa matière, ni changer celle d'un collègue : le serveur répond **403** et le refus est tracé (`access.denied`). Repasser un professeur en élève **efface** la matière. Détail : [`docs/V3.1-ROLE-PROFESSEUR.md`](docs/V3.1-ROLE-PROFESSEUR.md) |
| **Bulletin de l'élève (V2.9)** | Nouvel onglet **Bulletin** (barre mobile) et entrée **« Mon bulletin »** : `GET /mon-bulletin` présente le bulletin complet de l'élève connecté — identité, **moyenne générale**, **mention**, **rang / effectif**, résultats par matière avec appréciation, trimestres, cours suivis, appréciation générale et signatures. L'identifiant vient de la session : un élève ne voit jamais le bulletin d'un autre. Bouton **Imprimer / PDF**. Détail : [`docs/V2.9-CAPTURE-BULLETIN.md`](docs/V2.9-CAPTURE-BULLETIN.md) |
| **Connexion (V2.7)** | À la page de connexion comme sur l'accueil, un seul champ accepte **l'identifiant, l'adresse e-mail ou le nom complet**. Majuscules, accents, espaces, points et tirets n'ont aucune importance, et l'ordre des mots du nom non plus (`Rakoto Miora` = `Miora Rakoto`). Le **mot de passe**, lui, reste exactement le même. Un nom tronqué ou une écriture qui désigne deux comptes est refusé. Détail : [`docs/V2.7-CONNEXION.md`](docs/V2.7-CONNEXION.md) |
| **Icônes (V2.6)** | Dans **Ajout des cours**, chaque matière et chaque cours reçoit l'icône de son choix : **icône de la plateforme**, **emoji** (40 propositions cliquables) ou **image envoyée** depuis la galerie (PNG/JPG/GIF/WEBP, 512 Ko max). L'icône d'une matière déjà créée se **modifie** à tout moment (« Changer l'icône de … »), réservé au fondateur. L'image est **conservée dans la base** : elle survit aux redéploiements. Détail : [`docs/V2.6-ICONES.md`](docs/V2.6-ICONES.md) |
| **Toutes les matières (V2.5)** | Les **onglets de matières** arrivent dans **Exercices** (`/exercices?matiere=…`) et **Examens** (`/examens?matiere=…`), avec un compteur par onglet et un badge de matière. La **Battle** laisse l'élève choisir sa matière (TIC, Histoire-Géographie, EPS, Anglais, Philosophie) ; une matière sans au moins 5 questions est grisée et **refusée par le serveur**. **Ma progression** affiche « Avancement par matière » et **Mes résultats** un bilan par matière. Le menu de l'élève parle de **« Modules d'étude »**. Le programme des quatre nouvelles matières (cours, leçons, exercices, examens — 12 questions chacune) s'installe avec `python seed.py seed-subjects`. Détail : [`docs/V2.5-MULTIMATIERES.md`](docs/V2.5-MULTIMATIERES.md) |
| **Trois interfaces (V2.3)** | **Trois menus réellement distincts**, construits dans `base.html` en trois blocs exclusifs : *Pilotage / Pédagogie / Communauté / Contrôle du fondateur* (SUPER ADMIN), *Espace professeur / Mes cours / Vie de classe* (ADMIN), *Mon espace / Compétition / Suivi / Communauté* (ÉLÈVE). Aucune entrée partagée : le fondateur ne joue pas en Battle, le professeur ne voit ni « Gestion des administrateurs » ni « Journal d'audit », l'élève dispose du **Classement** et de **Ma progression**. Détail : [`docs/V2.3-INTERFACES.md`](docs/V2.3-INTERFACES.md) |
| **Nouvelles pages V2.3** | Élève : `GET /classement` (podium, rang personnel, points détaillés), `GET /ma-progression`, `GET\|POST /parametres` (thème et bannière enregistrés sur le compte, colonne `users.prefs`). Personnel : `GET\|POST /admin/administrateurs` (créer un professeur, le repasser élève — jamais SUPER ADMIN), `GET /admin/cours`, `GET /admin/progression` (filtres groupe / niveau) |
| **Expérience** | Design premium bleu nuit / bleu électrique / cyan, mode sombre **et** clair, animations légères, responsive Android / iPhone / tablette / desktop, PWA installable, accessibilité (focus visibles, `prefers-reduced-motion`) |

---

## 2. Architecture

```
Navigateur (HTML/CSS/JS, aucune dépendance externe)
        │  HTTPS · cookies HttpOnly / Secure / SameSite
        ▼
Flask (application monolithe modulaire, blueprints)
   ├── Sécurité transverse : CSRF, CSP, rate limiting, sessions serveur, audit
   ├── SQLAlchemy ORM  ───────────►  SQLite (local) / PostgreSQL (production)
   └── Stockage fichiers (instance/uploads, noms aléatoires, accès authentifié)
```

Documentation complète : [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) · [`docs/DATABASE.md`](docs/DATABASE.md)
· [`docs/SECURITY.md`](docs/SECURITY.md) · [`docs/DEPLOYMENT.md`](docs/DEPLOYMENT.md) · [`docs/TESTING.md`](docs/TESTING.md).

### Arborescence

```
ticmaster/
├── app/
│   ├── __init__.py            # fabrique d'application, hooks, erreurs, CSP
│   ├── extensions.py          # SQLAlchemy
│   ├── models.py              # 24 modèles de données (`users.prefs` en V2.3)
│   ├── seed_content.py        # programme pédagogique (12 modules, 69 questions)
│   ├── utils.py               # slug, rendu Markdown sécurisé, uploads, pagination
│   ├── mailer.py              # envoi SMTP facultatif
│   ├── security/
│   │   ├── core.py            # sessions, CSRF, rate limiting, décorateurs de rôle
│   │   └── hashing.py         # Argon2id (repli scrypt)
│   ├── blueprints/
│   │   ├── auth.py            # connexion, déconnexion, mots de passe
│   │   ├── public.py          # accueil, à propos, /sante, PWA
│   │   ├── user.py            # espace apprenant, profil, présence, historique,
│   │   │                      #   /classement, /ma-progression, /parametres (V2.3)
│   │   ├── learning.py        # cours, leçons, exercices, résultats, fichiers
│   │   ├── exam.py            # examens surveillés (anti-fraude)
│   │   ├── social.py          # messagerie + battles
│   │   └── admin.py           # administration complète
│   │                          #   /admin/administrateurs, /admin/cours,
│   │                          #   /admin/progression              (V2.3)
│   ├── templates/             # base, base_public, base_exam, macros, public, auth,
│   │                          # user (20), admin (18), errors (6)
│   └── static/
│       ├── css/app.css        # design system complet
│       ├── js/app.js          # thème, menu, toasts, formulaires
│       ├── js/exam.js         # surveillance d'examen + minuteur
│       ├── js/chat.js         # messagerie (polling)
│       ├── js/battle.js       # logique des battles
│       └── img/               # logo SVG + icônes PWA (192/512/apple)
├── docs/                      # architecture, base de données, sécurité, déploiement, tests
├── tests/
│   ├── test_app.py            # tests automatisés (pytest)
│   ├── test_battles_roles.py  # permissions des battles
│   └── test_spaces.py         # les trois interfaces (V2.3)
├── tools/verify.py            # contrôles de bout en bout sur une instance
├── tools/verifier_arbre.py    # l'arbre local est-il exactement celui du serveur ?
├── tools/construire_release.sh # archive de release relue : zéro secret, sinon refus
├── config.py                  # configuration par variables d'environnement
├── seed.py                    # installation : base, super admin, contenu, démo
├── run.py / wsgi.py           # développement / production
├── requirements.txt · requirements-dev.txt
├── Procfile · render.yaml · runtime.txt
├── .env.example
└── README.md
```

---

## 3. Installation locale

**Prérequis :** Python 3.11+ (3.12 recommandé), Git.

```bash
git clone https://github.com/VOTRE_COMPTE/ticmaster.git
cd ticmaster

python -m venv .venv
source .venv/bin/activate          # Windows : .venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env
python -c "import secrets; print('SECRET_KEY=' + secrets.token_hex(48))"   # coller dans .env
# En local (http://) : COOKIE_SECURE=0

python seed.py init                 # tables + paramètres
python seed.py superadmin --username Aupairworld Mada   # 1er SUPER ADMIN (mot de passe demandé en aveugle)
python seed.py seed                 # 12 modules, exercices, examens, annonces
python seed.py demo                 # (facultatif) comptes de démonstration

python run.py                       # http://127.0.0.1:5000
```

Le serveur écoute sur `0.0.0.0` : depuis un téléphone Android connecté au même Wi-Fi,
ouvrir `http://IP_DU_PC:5000`.

### Commandes

| Commande | Rôle |
|---|---|
| `python run.py` | Serveur de développement |
| `gunicorn wsgi:app -b 0.0.0.0:8000 -w 2 --threads 4` | Serveur de production local |
| `python seed.py bootstrap` | Tout-en-un idempotent (production/Render) : tables, super admin, contenu |
| `python seed.py seed` | (Re)charge le contenu pédagogique TIC — idempotent |
| `python seed.py seed-subjects` | **V2.5** : installe le programme (cours, exercices, examens) des autres matières — idempotent |
| `python seed.py demo` / `reset-demo` | Crée / supprime les comptes de démonstration |
| `pytest -q` | Tests automatisés |
| `flask --app wsgi init-db` | Crée les tables via la CLI Flask |

---

## 4. Procédure de création du premier SUPER ADMIN

Aucune inscription publique n'existe. Le premier compte privilégié est créé **hors ligne** :

```bash
python seed.py superadmin --username Aupairworld Mada --full-name "Aupairworld Mada" --email "vous@exemple.mg"
```

- mot de passe demandé via `getpass` (aucun écho, aucun historique shell) ;
- ou fourni ponctuellement :
  ```bash
  SUPER_ADMIN_PASSWORD='MotDePasseFort!2026' python seed.py superadmin --username Aupairworld Mada
  ```
- politique : 10 caractères minimum, majuscule, minuscule, chiffre, caractère spécial ;
- si le compte existe déjà, la commande met à jour son mot de passe et son rôle (procédure de secours).

**Aucun mot de passe n'est présent dans le code source.** `.env` n'est jamais versionné
(voir `.gitignore`) et `SUPER_ADMIN_PASSWORD` ne sert qu'à l'installation.

> Comptes de démonstration (`python seed.py demo`) : `admin.demo / AdminDemo2026!` et
> `apprenant / Apprenant2026!` — à supprimer (`reset-demo`) avant toute production.

---

## 5. Configuration (`.env`)

| Variable | Description | Défaut |
|---|---|---|
| `SECRET_KEY` | Signature des sessions Flask (**obligatoire**) | valeur de dev |
| `DATABASE_URL` | `postgresql://…` (prod) ou vide ⇒ SQLite locale | SQLite |
| `COOKIE_SECURE` | `1` en HTTPS, `0` en local | `1` en prod |
| `AUTH_SESSION_HOURS` | Durée de session | `8` |
| `LOGIN_MAX_ATTEMPTS` / `LOGIN_LOCK_MINUTES` | Verrouillage par compte | `5` / `15` |
| `LOGIN_IP_MAX_ATTEMPTS` / `LOGIN_IP_WINDOW_MINUTES` | Limitation par IP | `12` / `10` |
| `MAX_CONTENT_MB` | Taille maximale d'un fichier | `30` |
| `PRESENCE_ONLINE_SECONDS` | Fenêtre « en ligne » | `120` |
| `MAIL_*` | SMTP facultatif (notifications) | désactivé |

Aucun secret n'est stocké en base ni dans le code.

---

## 6. Tests

```bash
pip install -r requirements-dev.txt
pytest -q                       # 292 tests
BASE=http://127.0.0.1:5055 python tools/verify.py   # 374 contrôles HTTP réels
```

Le guide de recette (fonctionnel + sécurité, cas attendus) est dans [`docs/TESTING.md`](docs/TESTING.md) :
contrôle d'accès, CSRF, force brute, XSS, injection, élévation de privilèges, anti-fraude d'examen,
révocation de session.

---

### Espace « chef d'établissement » (super administrateur)

Le super administrateur est **professeur de TIC**, pas apprenant : il ne passe aucun examen
et n'a pas de statistiques personnelles. À la place, il dirige la scolarité :

| Page | Contenu |
|---|---|
| **Notes des élèves** (`/admin/notes`) | Relevé complet : rang, progression, moyenne exercices/examens, note sur 20, mention, export CSV |
| **Bulletin individuel** (`/admin/notes/<id>`) | Note générale, mention, rang, résultats par module et par trimestre, historique des tentatives |
| **Statistiques de la classe** (`/admin/statistiques`) | Moyenne et médiane, distribution sur 20, mentions, résultats par module, épreuves les plus difficiles, activité sur 14 jours, palmarès et élèves à soutenir |

Ces trois pages sont protégées côté serveur : un simple administrateur ou un utilisateur reçoit un **403**.

### Messagerie de classe

*Messages → Messages de classe.* Le professeur choisit le destinataire : **toute la classe**,
un **niveau** (ex. 1ère), un **groupe** (1 à 99) ou un niveau + groupe. Un seul envoi, tous les
élèves concernés sont prévenus en temps réel.

* L'élève **ne peut pas écrire dans le salon** : il lit, et répond en **privé** au professeur
  (bouton « Répondre au professeur en privé »).
* Chaque message affiche son état : « Envoyé », « Lu », puis « **Lu par N / N** » — le nombre de
  lecteurs est rafraîchi automatiquement toutes les 12 secondes.
* Un élève d'une autre classe reçoit un **403** : l'appartenance est vérifiée côté serveur.

### Mode « mise à jour du site »

*Administration → Paramètres → onglet « Mise à jour du site »*. Un interrupteur ferme la plateforme :
les visiteurs et les élèves voient une page d'attente animée (HTTP 503, réactualisation automatique),
tandis que les administrateurs conservent l'accès. Un examen déjà commencé peut toujours être terminé.

## 7. Déploiement

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/rzkmyazi/ticmaster)

**Mise en ligne en 3 écrans, sans aucune commande** : guide illustré → [`docs/RENDER.md`](docs/RENDER.md)
Procédure détaillée (GitHub, Render, Cloudflare, PythonAnywhere) → [`docs/DEPLOYMENT.md`](docs/DEPLOYMENT.md)
Seconde installation, gratuite, sur PythonAnywhere → [`docs/PYTHONANYWHERE.md`](docs/PYTHONANYWHERE.md)

1. **GitHub** — dépôt : <https://github.com/rzkmyazi/ticmaster>
2. **Render** — cliquer sur le bouton ci-dessus, se connecter avec GitHub, saisir
   `SUPER_ADMIN_PASSWORD` puis *Apply*. `render.yaml` crée le service web et le PostgreSQL,
   et `python seed.py bootstrap` installe automatiquement tables, super administrateur,
   12 modules et 69 questions (opération idempotente). Health check : `/sante`.
3. **Cloudflare** — domaine, proxy DNS, SSL « Full (strict) », cache `/static/*`, limitation de
   débit sur `/auth/connexion`.
4. **PythonAnywhere** — alternative documentée (WSGI + MySQL/PostgreSQL).

## 8. Limites connues et recommandations

- **Rate limiting en mémoire** : par processus. En production multi-instances, brancher Redis
  (`flask-limiter`) — voir `docs/SECURITY.md`.
- **Fichiers téléversés** : disque local. Sur Render (disque éphémère), monter un disque persistant
  ou externaliser vers S3 / Cloudflare R2.
- **Notifications e-mail** : facultatives (`MAIL_ENABLED=1`) ; sans SMTP, la récupération de mot de
  passe passe par le super administrateur (procédure intégrée).
- **Sauvegardes** : politique 3-2-1 et commandes `pg_dump` / `pg_restore` documentées dans l'espace
  admin « Sauvegardes » et dans `docs/DEPLOYMENT.md`.

---

© 2026 **TIC MASTER** — *by_Aupairworld Mada*. Tous droits réservés.
