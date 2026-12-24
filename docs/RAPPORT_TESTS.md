# Rapport de test — Web Tours (Mini-projet Qualité de logiciels)

**Étudiant :** Ghassen Saidi — **Matière :** Qualité de logiciels
**Application :** Web Tours (site de réservation de vols, archive `WebTours.zip`)
**Suivi :** projet Jira **WT** « Web Tours » · **Dépôt :** github.com/ghassenTn/webtours-testing

## 1. Présentation de l'application

Web Tours permet à un visiteur de s'inscrire, de se connecter, de rechercher
des vols entre 10 villes (Denver, Frankfurt, London, Los Angeles, Paris,
Portland, San Francisco, Seattle, Sydney, Zurich), de choisir un vol
(4 horaires/jour, classes Coach/Business/First), de payer par carte bancaire,
de recevoir une facture et de retrouver ses réservations dans un itinéraire.
La page d'administration (`admin.pl`) permet de reconfigurer le comportement
du serveur (erreurs simulées, délais, redirections) pour les tests de charge.

Techniquement : pages HTML à **frames** imbriquées et scripts **Perl CGI**
(`welcome.pl`, `nav.pl`, `login.pl`, `reservations.pl`, `itinerary.pl`,
`admin.pl`, `error.pl`). L'état est porté par deux cookies (`MSO` = session,
`MTUserInfo` = utilisateur) et par des fichiers texte par compte
(`MTData/users/<hash>/<username>`).

## 2. Environnement d'exécution

| Élément | Sujet d'origine (Windows) | Réalisation du projet (Linux/Docker) |
|---|---|---|
| Serveur | Apache Windows (`StartServer.bat`, `httpd.exe`) port 1080 | Apache 2.4 + Perl sous Docker, port 1080 |
| Perl | Strawberry Perl 5.10.1.0 | Perl système + `libcgi-pm-perl` |
| Java | Java 8 pour les applets calendrier | Applets obsolètes dans les navigateurs modernes : dates saisies dans les champs texte |
| URL | http://127.0.0.1:1080/WebTours/index.htm | identique |

L'archive d'origine étant Windows (`.exe`), un **portage Linux minimal** a été
réalisé dans `docker/webtours/` sans modifier la logique métier : shebang
absolu, `PERL5LIB` (Perl ≥ 5.26 a retiré `.` de `@INC`, les scripts font
`require "systemPaths"`), shim `ctime.pl`, et remplacement des fonctions
`dump()` / `startform()` disparues de CGI.pm récent (`start_form`, `dump_vars`).

## 3. Organisation Jira (projet WT)

- **7 Epics** = 6 modules fonctionnels + « Plan de test et execution Web Tours » (WT-1).
- **13 User Stories** (WT-8 → WT-20) avec critères d'acceptation et story points.
- **30 cas de test** (WT-21 → WT-50) : chaque tâche « TC-FT/ET/BT/PT-xx » est
  rattachée à l'Epic de son module et liée à la story vérifiée.
- **Plan de test** : WT-51 · **Plan d'exécution** : WT-52 (sprint « WebTours Sprint 1 »).
- **10 Bugs** : WT-53 → WT-62.

> L'instance ne contient pas les types Xray (Test Plan / Test / Test Execution) :
> l'équivalent natif ci-dessus est utilisé (Epic + tâches de cas de test reliées
> aux stories + sprint d'exécution), ce qui donne la même traçabilité.

## 4. Stratégie de test

Deux niveaux complémentaires :

1. **Suite HTTP (pytest + requests)** — le client reproduit fidèlement le
   navigateur : cookie `MSO`, jeton `userSession` lu dans `nav.pl`,
   enchaînement frame par frame (accueil → inscription/connexion → recherche →
   choix des vols → paiement → facture → itinéraire). Rapide et rejouable :
   chaque test crée un compte unique.
2. **Smoke test navigateur (Selenium + Chrome headless)** — vérifie que les
   frames imbriquées se rendent dans un vrai navigateur et que la connexion
   par l'interface fonctionne de bout en bout.

Types de tests appliqués par dossier : **FT** (fonctionnel), **ET** (erreurs),
**BT** (limites : 0, négatif, extrême, `maxlength`), **PT** (permissions :
sans login, isolation entre comptes, cookie forgé, XSS, fuite d'URL).
Les tests qui prouvent un bug sont en `xfail` avec la clé Jira en raison :
la suite reste exploitable en continu (Jenkins vert) et le rapport JUnit
liste les XFAIL.

## 5. Cas de test et résultats

| Cas | Type | Story | Résultat |
|---|---|---|---|
| TC-FT-01 Page d'accueil et frameset | FT | WT-18 | ✅ Réussi |
| TC-FT-02 Cookie MSO et navigation | FT | WT-18 | ✅ Réussi |
| TC-FT-03 Formulaire d'inscription, ressources | FT | WT-18 | ✅ Réussi |
| TC-FT-04 Inscription nouveau compte | FT | WT-10 | ✅ Réussi |
| TC-FT-05 Connexion et menu | FT | WT-8 | ✅ Réussi |
| TC-FT-06 Déconnexion (sign off) | FT | WT-15 | ✅ Réussi |
| TC-FT-07 Formulaire de recherche | FT | WT-12 | ✅ Réussi |
| TC-FT-08 Résultats aller-retour / aller simple | FT | WT-14 | ✅ Réussi |
| TC-FT-09 Prix par classe, total avant paiement | FT | WT-11 | ✅ Réussi |
| TC-FT-10 Achat et facture (1400 $ / 350 $) | FT | WT-16 | ✅ Réussi |
| TC-FT-11 Itinéraire, cumul, suppression | FT | WT-13 | ✅ Réussi |
| TC-FT-12 Smoke navigateur Selenium | FT | WT-18 | ✅ Réussi (local) |
| TC-ET-01 Mot de passe incorrect / inconnu | ET | WT-8 | ✅ Réussi |
| TC-ET-02 Mot de passe vide à la connexion | ET | WT-8 | ✅ Réussi |
| TC-ET-03 Confirmation différente à l'inscription | ET | WT-10 | ✅ Réussi |
| TC-ET-04 Mdp vide, username pris, caractères spéciaux | ET | WT-10 | ✅ Réussi |
| TC-ET-05 Sans jeton / jeton falsifié (`Illegal Access`) | ET | WT-8 | ✅ Réussi |
| TC-ET-06 Pages d'erreur `error.pl` | ET | WT-18 | ✅ Réussi |
| TC-ET-07 Dates invalides / passées | ET | WT-12 | ❌ Échoué → **WT-56** |
| TC-ET-08 Paiement invalide (carte vide/`abc`, `99/99`) | ET | WT-9 | ❌ Échoué → **WT-58** |
| TC-BT-01 Passagers 0 et négatifs | BT | WT-11 | ❌ Échoué → **WT-55** |
| TC-BT-02 Passagers extrêmes (`9999`, 9 chiffres, `abc`) | BT | WT-11 | ❌ Échoué → **WT-55** |
| TC-BT-03 Borne valide : 1 passager | BT | WT-11 | ✅ Réussi |
| TC-BT-04 Dates/villes limites + cas nominal | BT | WT-12 | ❌ Échoué → **WT-56**, **WT-57** (nominal ✅) |
| TC-BT-05 Username long, carte longue, nom très long | BT | WT-10 | ❌ Échoué → **WT-58**, **WT-61**, **WT-62** |
| TC-PT-01 `admin.pl` sans authentification | PT | WT-19 | ❌ Échoué → **WT-53** |
| TC-PT-02 Recherche et achat sans compte | PT | WT-9 | ❌ Échoué → **WT-54** |
| TC-PT-03 Itinéraire sans login / après déconnexion | PT | WT-13 | ⚠️ Partiel → **WT-54** (déconnexion ✅) |
| TC-PT-04 Isolation entre comptes, cookie forgé | PT | WT-13 | ✅ Réussi |
| TC-PT-05 Mot de passe dans l'URL et XSS stockée | PT | WT-8 | ❌ Échoué → **WT-59**, **WT-60** |

## 6. Exécution et résultats chiffrés

Environnement d'exécution : application Docker (port 1080), suite Python
`pytest` exécutée en local puis rejouée par Jenkins (voir §7).

| Dossier | Tests | Passed | XFAIL (bugs) |
|---|---|---|---|
| FT (+ Selenium) | 22 | 22 | 0 |
| ET | 15 | 11 | 4 |
| BT | 14 | 3 | 11 |
| PT | 9 | 3 | 6 |
| **Total** | **60** | **39** | **21** |

Vérifications tarifaires remarquables : Denver→Paris Coach 08:00 = **350 $**
(base 319 $ × 1,10), Business = **508 $** (× 1,45), aller-retour 2 passagers =
**1400 $** — conformes à la grille `flightData` de l'application.

## 7. Exécution continue (Git + Jenkins)

- Dépôt GitHub public `ghassenTn/webtours-testing` (application portée,
  suite de tests, `Jenkinsfile`, `docker-compose.yml`).
- Jenkins (Docker, port 8080) : job pipeline « webtours-testing » depuis le
  dépôt → venv → contrôle de l'application → `pytest tests`
  avec rapport JUnit archivé à chaque build. Le test Selenium est
  automatiquement *skipped* en Jenkins (pas de navigateur dans l'image) :
  il se lance en local avec Chrome.

**Builds de mise au point :** #1 échec (option `timestamps` sans plugin),
#2 échec (paramètre du plugin de nettoyage `ws-cleanup`), #3 échec
(import du smoke navigateur en environnement sans Selenium → corrigé par
un `skip` propre), **#4 SUCCESS** : `38 passed, 1 skipped, 21 xfailed`
en 6,15 s, rapport JUnit archivé sur le build.
En local avec Chrome, le smoke Selenium passe aussi (39 passed au total).

**Captures d'écran** (`docs/captures/`) : page d'accueil dans les frames
(`01-accueil.png`), espace connecté après login par l'interface
(`02-espace-connecte.png`), et page d'administration servie directement
en session anonyme, sans aucun login (`03-admin-sans-login.png`, bug WT-53).

## 8. Bugs détectés (10)

| Ticket | Priorité | Résumé |
|---|---|---|
| WT-53 | Highest | `admin.pl` accessible sans aucun login (configuration serveur ouverte) |
| WT-54 | High | Recherche/achat possibles sans compte ; facture émise sans sauvegarde ; `itinerary.pl` répond 200 sans login |
| WT-55 | Highest | Passagers non validés : 0 passager → facture 0 $, −2 passagers → **total −1400 $**, `abc`/`9999`/9 chiffres acceptés |
| WT-56 | High | Dates non validées : passé accepté, retour avant départ accepté, `99/99/9999` tronque la page sans message |
| WT-57 | High | Départ = arrivée accepté : vols Denver→Denver à **0 $** |
| WT-58 | High | Paiement non validé : carte vide, `abc`, expiration `99/99`, carte de 30 caractères acceptées |
| WT-59 | Highest | **XSS stockée** : un prénom `<script>…</script>` est recopié brut dans la facture et l'itinéraire |
| WT-60 | Medium | Mot de passe erroné recopié **en clair dans l'URL** de la page d'erreur |
| WT-61 | Highest | Mot de passe **stocké en clair** dans le fichier du compte (vérification manuelle serveur) |
| WT-62 | Low | Limites incohérentes : username de 40 caractères accepté (connexion limitée à 14), nom de passager de 600 caractères accepté |

## 9. Analyse

- **Les parcours nominaux fonctionnent** : inscription, connexion, recherche,
  calcul des prix par classe et par horaire, achat, itinéraire et suppression
  sont cohérents et reproductibles.
- **La validation est presque uniquement côté navigateur** (JavaScript
  optionnel, désactivé par défaut via les options serveur) : en envoyant les
  requêtes directement, toutes les limites disparaissent — d'où les bugs
  BT/ET (passagers, dates, paiement). C'est la cause racine commune de
  WT-55 → WT-58 et WT-62.
- **L'autorisation est absente** : aucun script ne vérifie l'état de connexion
  avant d'agir (admin, recherche, achat). L'isolation par compte fonctionne
  pour l'affichage des itinéraires (cookie + dossier par utilisateur), mais
  le cookie utilisateur est émis sans protection et les données saisies ne
  sont pas échappées (XSS), ni les mots de passe hachés.
- Correctifs recommandés (hors périmètre du test) : validation serveur
  systématique (bornes passagers 1–9, dates futures et ordre départ/retour,
  villes distinctes, format carte/expiration), contrôle de session dans
  chaque script protégé, hachage salé des mots de passe, échappement HTML
  des sorties, et retrait du mot de passe des URL.

## 10. Limites du test

- Applets Java des champs date : obsolètes, remplacées par la saisie texte
  (les formats limites sont donc testés en envoi direct).
- Pas de types Xray sur l'instance : équivalent natif Jira (WT-51/52).
- Selenium non exécuté en Jenkins (pas de Chrome dans l'image) : couvert en
  local, ignoré proprement (`skip`) en continu.
- Les données de test (`MTData`) persistent dans le conteneur : les comptes
  uniques par test garantissent la rejouabilité sans nettoyage.
