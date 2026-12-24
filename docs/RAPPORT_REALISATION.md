# Rapport de réalisation — Mini-projet « Tester une application Web : Web Tours »

**Étudiant :** Ghassen Saidi · **Matière :** Qualité de logiciels
**Date :** 24 décembre 2026
**Application testée :** Web Tours (site de réservation de vols), archive `WebTours.zip`
**Suivi :** Jira projet **WT** · **Code :** github.com/ghassenTn/webtours-testing · **CI :** Jenkins (Docker)

---

## Résumé

L'application Web Tours a été installée, testée par module et par type de
test (fonctionnel FT, erreurs ET, limites BT, permissions PT), suivie dans
Jira avec un plan de test et un plan d'exécution joués en sprint, puis
rejouée en continu via Git + Jenkins. Sur **60 tests**, **39 passent** et
**21 échouent**, correspondant à **10 bugs confirmés** (WT-53 → WT-62),
dont 4 en priorité Highest. Les parcours nominaux (inscription, connexion,
recherche, achat, facture, itinéraire) fonctionnent correctement ; la
cause racine des défauts est l'absence de validation et de contrôle
d'accès côté serveur.

## 1. Installation de l'application

L'archive fournie contient un serveur Apache Windows (`httpd.exe`,
`StartServer.bat`) et des scripts Perl CGI, prévus pour être lancés sous
Windows avec Java 8 et Strawberry Perl, sur `http://127.0.0.1:1080/WebTours/index.htm`.

L'environnement de travail étant Linux, l'application a été portée sous
Docker (image Apache 2.4 + Perl + module CGI), **sans changer sa logique
métier** : mêmes scripts, mêmes pages, même port 1080.

- shebang rendu absolu (`#!/usr/bin/perl`) ;
- `PERL5LIB` vers `cgi-bin` (Perl ≥ 5.26 a retiré `.` de `@INC`, les scripts
  font `require "systemPaths"`) ;
- shim de compatibilité `ctime.pl` (absent des Perl modernes) ;
- remplacement des fonctions `dump()` / `startform()` disparues de CGI.pm
  récent (`dump_vars`, `start_form`) ;
- nettoyage de fichiers résiduels (`itinerary.pl.bak`, ancien compte).

Les applets Java de calendrier des champs date sont obsolètes dans les
navigateurs modernes : les dates sont saisies dans les champs texte,
ce qui couvre justement les tests de dates invalides.

## 2. Part 1 — Projet Jira WT

Projet **WT « Web Tours »** (Scrum, company-managed), 62 tickets :

| Élément | Quantité | Détail |
|---|---|---|
| Epics | 7 | 6 modules + « Plan de test et execution » (WT-1) |
| User Stories | 13 | WT-8 → WT-20, avec critères d'acceptation et story points (1–5) |
| Cas de test | 30 | WT-21 → WT-50 (TC-FT-01→12, TC-ET-01→08, TC-BT-01→05, TC-PT-01→05), chacun lié à sa story |
| Plan de test | 1 | WT-51 (périmètre, types FT/ET/BT/PT, critères d'entrée/sortie) |
| Plan d'exécution | 1 | WT-52 (résultats consignés en commentaires) |
| Bugs | 10 | WT-53 → WT-62 (Steps to reproduce / Expected / Actual) |
| Sprint | 1 | « WebTours Sprint 1 » : créé, 45 tickets ajoutés, activé, exécuté, fermé |

Composants créés : Accueil et navigation, Authentification, Recherche de
vols, Réservation et paiement, Itinéraire, Administration.

> **Note Xray :** l'instance Jira ne contient pas les types Xray
> (Test Plan / Test / Test Execution) — vérifié dans la configuration.
> L'équivalent natif a donc été utilisé : Epic = plan par module,
> tâche « TC-… » = cas de test relié (Relates) à la story vérifiée,
> sprint = plan d'exécution. La traçabilité exigée est conservée.

**Exécution du sprint :** les cas réussis sont passés en « Terminé »,
les cas en échec en « En cours » avec un commentaire de verdict et le lien
vers leur bug ; les stories touchées par un bug sont restées « En cours ».
Résultat global consigné sur WT-52.

## 3. Part 2 — Tests automatiques

### 3.1 Stratégie

Deux niveaux complémentaires :

- **Suite HTTP pytest/requests** — un client reproduit le navigateur :
  cookie de session `MSO`, jeton caché `userSession` lu dans `nav.pl`,
  enchaînement frame par frame (accueil → inscription/connexion →
  recherche → choix des vols → paiement → facture → itinéraire →
  suppression). Chaque test crée un compte unique : la suite est
  rejouable sans nettoyage.
- **Smoke test Selenium/Chrome** — vérifie le rendu des frames imbriquées
  dans un vrai navigateur et la connexion par l'interface.

Les tests qui prouvent un bug sont marqués `xfail` avec la clé Jira en
raison : la suite reste verte en CI et le rapport JUnit liste les XFAIL.

### 3.2 Organisation et résultats

| Dossier | Type | Tests | Passed | XFAIL (bugs) |
|---|---|---|---|---|
| `tests/FT/` | Functional | 21 (+1 Selenium) | 22 | 0 |
| `tests/ET/` | Error | 15 | 11 | 4 |
| `tests/BT/` | Boundary | 14 | 3 | 11 |
| `tests/PT/` | Permission | 9 | 3 | 6 |
| **Total** | | **60** | **39** | **21** |

Vérifications tarifaires (grille `flightData` de l'application) :
Denver→Paris Coach 08:00 = 350 $ (319 × 1,10), Business = 508 $ (× 1,45),
aller-retour 2 passagers = 1400 $ — conformes.

### 3.3 Bugs détectés (10)

| Ticket | Priorité | Résumé |
|---|---|---|
| WT-53 | Highest | Page d'administration `admin.pl` accessible sans aucun login (configuration serveur ouverte à tous) |
| WT-55 | Highest | Nombre de passagers non validé : **−2 passagers → facture de −1400 $** ; 0 passager → facture à 0 $ ; `abc`, 9999 et 9 chiffres acceptés |
| WT-59 | Highest | **XSS stockée** : un prénom `<script>alert(1)</script>` est recopié brut dans la facture et l'itinéraire |
| WT-61 | Highest | Mot de passe **stocké en clair** dans le fichier du compte (vérification manuelle sur le serveur) |
| WT-54 | High | Recherche et achat possibles sans compte ; facture « Reservation Made » émise alors que rien n'est sauvegardé ; `itinerary.pl` répond 200 sans login |
| WT-56 | High | Dates non validées : passé accepté, retour avant départ accepté, date `99/99/9999` tronquant la page sans message |
| WT-57 | High | Ville de départ = arrivée acceptée : vols Denver→Denver à **0 $** |
| WT-58 | High | Paiement non validé : carte vide, `abc`, expiration `99/99`, carte de 30 caractères acceptées |
| WT-60 | Medium | Mot de passe erroné recopié **en clair dans l'URL** de la page d'erreur |
| WT-62 | Low | Limites incohérentes : username de 40 caractères accepté (connexion limitée à 14), nom de passager de 600 caractères accepté |

### 3.4 Analyse

- Les **parcours nominaux fonctionnent** : inscription, connexion,
  recherche, calcul des prix par classe/horaire, achat, itinéraire et
  suppression sont cohérents et reproductibles.
- **Validation presque uniquement côté navigateur** (JavaScript optionnel,
  désactivé par défaut via les options serveur) : en envoyant les requêtes
  directement, toutes les limites disparaissent (bugs BT/ET).
- **Autorisation absente** : aucun script protégé ne vérifie la connexion.
  L'isolation des itinéraires entre comptes fonctionne, mais le cookie
  utilisateur n'est pas protégé, les sorties ne sont pas échappées (XSS)
  et les mots de passe ne sont pas hachés.
- Correctifs recommandés : validation serveur systématique (passagers
  1–9, dates futures et ordre départ/retour, villes distinctes, format
  carte/expiration), contrôle de session dans chaque script, hachage salé
  des mots de passe, échappement HTML, retrait du mot de passe des URL.

## 4. Git et Jenkins

- **GitHub public :** `ghassenTn/webtours-testing` — application portée,
  suite de tests, `Jenkinsfile`, `docker-compose.yml`, ce rapport.
  Commits par thème : application/docker, tests FT/ET/BT/PT + Selenium,
  CI Jenkins, documentation.
- **Jenkins (Docker, port 8080)** : job pipeline « webtours-testing »
  depuis le dépôt → création d'un venv → contrôle de l'application →
  `pytest tests` → rapport **JUnit archivé** à chaque build.
  Le smoke Selenium est *skipped* en Jenkins (pas de navigateur dans
  l'image) et passe en local avec Chrome.

| Build | Résultat | Cause / correction |
|---|---|---|
| #1 | FAILURE | Option `timestamps` sans plugin → plugin ajouté |
| #2 | FAILURE | Paramètre du plugin de nettoyage (`deleteDirs`) corrigé |
| #3 | FAILURE | Import Selenium en CI sans navigateur → `skip` propre (`selenium.webdriver`) |
| **#4** | **SUCCESS** | **38 passed, 1 skipped, 21 xfailed (6,15 s)** |

## 5. Partie plus — Testing avec TestSprite

En complément de la suite principale, un cycle de test **TestSprite**
(agent IA via MCP, outil choisi pour cette partie plus) a été exécuté
le 24/12/2026 contre l'application locale tunnelisée
(`localhost:1080`), avec le PRD du projet et un compte de test dédié.

- Plan généré : **26 cas** (TC001 → TC026) — code Playwright/Python,
  exécution navigateur réelle, rapports vidéo par test.
- Résultat : **24 passed / 2 failed (92,31 %)**, 13 crédits consommés
  sur le plan gratuit (150).
- ❌ TC009/TC011 : suppression d'itinéraire en échec (réservation toujours
  affichée / erreur de synchronisation) — non reproduit avec compte neuf
  dans la suite principale, tracé en **WT-65** (à confirmer).
- ⚠️ Écarts de couverture assumés dans l'analyse : les tests admin et
  TC025 passent sans vérifier les refus exigés par le PRD, donc
  **WT-53 / WT-56 / WT-57 non détectés** ; aucun cas sur les limites
  passagers (WT-55), le paiement invalide (WT-58), la XSS (WT-59) ni la
  fuite de mot de passe dans l'URL (WT-60).
- ✅ Concordance avec la suite principale sur inscription, validations,
  recherche, achat/facture, itinéraire vide et déconnexion.

| | Suite principale (pytest) | TestSprite (IA) |
|---|---|---|
| Tests | 60 | 26 |
| Passed | 39 | 24 |
| Failed / XFAIL | 21 (10 bugs avérés) | 2 (suppression itinéraire, à confirmer) |
| Périmètre fort | Limites BT + sécurité PT déterministes | Parcours fonctionnels générés zéro-code |

Rapport détaillé : `testsprite_tests/testsprite-mcp-test-report.md` ;
procédure complète : `testsprite/README_TESTSPRITE.md` ;
suivi Jira : WT-63, WT-64, WT-65.

## 6. Livrables

| Livrable | Emplacement |
|---|---|
| Application Web Tours (portage Linux/Docker) | `app/`, `docker/webtours/` |
| Suite de tests FT/ET/BT/PT + Selenium | `tests/` |
| Pipeline Jenkins + orchestration | `Jenkinsfile`, `docker-compose.yml`, `docker/jenkins/` |
| Suivi Jira (plan, exécution, bugs) | Projet WT (WT-1 → WT-62) |
| Rapport de tests détaillé | `docs/RAPPORT_TESTS.md` |
| Captures navigateur | `docs/captures/` |
| Ce rapport de réalisation | `docs/RAPPORT_REALISATION.md` (+ PDF) |
| Partie plus TestSprite (tests + rapport) | `testsprite/`, `testsprite_tests/` |

## 7. Reproduction

```bash
# Application seule (Docker)
docker compose up --build webtours
# http://localhost:1080/WebTours/index.htm

# Application + Jenkins
docker compose up --build
# Jenkins : http://localhost:8080 (admin / admin123, usage local uniquement)

# Tests en local
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python -m pytest tests -v            # suite complète
.venv/bin/python -m pytest tests/FT -v         # par type
.venv/bin/python -m pytest tests/selenium -v   # smoke navigateur (Chrome requis)
```

## 8. Limites

- Applets Java des dates obsolètes : saisies texte (couvre les cas limites).
- Types Xray absents de l'instance : équivalent natif (WT-51/WT-52).
- Selenium non exécuté en Jenkins (pas de Chrome dans l'image) : local uniquement.
- Données de test persistantes dans le conteneur : comptes uniques par test,
  rejouabilité garantie sans nettoyage.
