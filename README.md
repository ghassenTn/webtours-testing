# Web Tours — Mini-projet Qualité de logiciels (Ghassen Saidi)

Application **Web Tours** : site de réservation de vols en ligne (application
historique à frames HTML et scripts Perl CGI, livrée dans `WebTours.zip`).

Objectif du projet : tester l'application **par module** et **par type de test** :

| Dossier | Type | Contenu |
|---|---|---|
| `tests/FT/` | Functional Testing | parcours nominaux : accueil, inscription, connexion, recherche, achat, itinéraire |
| `tests/ET/` | Error Testing | mots de passe faux, jeton absent/falsifié, dates invalides, paiement invalide |
| `tests/BT/` | Boundary Testing | valeurs limites : 0 / négatif / 9999 passagers, même ville départ-arrivée, dates extrêmes, saisies trop longues |
| `tests/PT/` | Permission Testing | accès sans login, page admin publique, isolation entre comptes, XSS stockée, mot de passe dans l'URL |
| `tests/selenium/` | Smoke navigateur | frames imbriquées et connexion par l'interface dans Chrome |

Les tests qui documentent un **bug confirmé** sont marqués `xfail` avec la clé
du ticket Jira (ex. `Bug WT-55`) : la suite reste verte en Jenkins et le
rapport JUnit affiche les XFAIL.

## Résultats (dernière exécution)

- **60 tests** (59 HTTP + 1 Selenium) : **39 passed, 21 xfailed (bugs), 0 failed**
- Jenkins build #4 **SUCCESS** : 38 passed, 1 skipped (Selenium sans navigateur en CI), 21 xfailed — rapport JUnit archivé
- FT : 21/21 + Selenium · ET : 11 passed / 4 bugs · BT : 3 passed / 11 bugs · PT : 3 passed / 6 bugs
- **10 bugs** relevés dans Jira (projet **WT**, tickets WT-53 → WT-62)
- Rapport complet : [`docs/RAPPORT_TESTS.md`](docs/RAPPORT_TESTS.md)

## Lancer l'application

### Avec Docker (recommandé, Linux/macOS/Windows)

```bash
docker compose up --build webtours
# http://localhost:1080/WebTours/index.htm
```

### Installation d'origine (Windows)

D'après le sujet du TP : installer Java 8 et Strawberry Perl 5.10.1.0, puis
lancer `StartServer.bat` depuis le dossier extrait de `WebTours.zip`
(le serveur Apache Windows écoute sur le port 1080) :
<http://127.0.0.1:1080/WebTours/index.htm>

> **Note portage Linux** : l'archive contient `httpd.exe` (Windows), inutilisable
> sous Linux. L'application est donc portée sur Apache + Perl sous Docker,
> **sans changer la logique métier** (mêmes scripts CGI, mêmes pages) :
> shebang `#!/usr/bin/perl`, `PERL5LIB` (Perl moderne a retiré `.` de `@INC`),
> fichier `ctime.pl` de compatibilité, et remplacement des fonctions
> `dump()`/`startform()` disparues de CGI.pm récent (`start_form`, `dump_vars`).
> Les applets Java de calendrier des dates sont obsolètes dans les navigateurs
> modernes : les dates se saisissent manuellement dans les champs texte.

## Lancer les tests

Prérequis : Python 3.10+, application démarrée sur le port 1080.

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt

# Suite complète (FT/ET/BT/PT)
.venv/bin/python -m pytest tests -v

# Par dossier / par type
.venv/bin/python -m pytest tests/FT -v
.venv/bin/python -m pytest tests/ET tests/BT tests/PT -v

# Smoke test navigateur (Chrome requis, optionnel)
.venv/bin/pip install -r requirements-selenium.txt
.venv/bin/python -m pytest tests/selenium -v
```

La variable `WT_BASE_URL` permet de cibler une autre instance
(ex. `http://webtours:1080` en réseau Docker). Chaque test crée un compte
unique : les tests sont rejouables sans nettoyage des données.

## Jenkins (exécution continue)

```bash
docker compose up --build        # webtours (1080) + jenkins (8080)
```

1. Ouvrir <http://localhost:8080> — compte local `admin` / `admin123`
   (créé automatiquement, **usage local uniquement**).
2. *Nouveau item* → **Pipeline** → *Pipeline script from SCM* → Git :
   `https://github.com/ghassenTn/webtours-testing.git`, branche `main`,
   *Script Path* : `Jenkinsfile`.
3. **Build Now** : la pipeline crée un venv, installe `requirements.txt`,
   vérifie l'application puis exécute toute la suite
   (`pytest tests --junitxml=reports/junit.xml`).
   Le rapport JUnit et les artefacts sont archivés sur le build
   (le test Selenium est *skipped* en Jenkins : pas de navigateur dans l'image).

## Partie plus — TestSprite (bonus demandé)

En complément, un testing avec **TestSprite** (agent IA via MCP) est
préparé : PRD prêt à téléverser (`testsprite/PRD_WebTours.md`), config
MCP sans secret en clair, script de setup
(`testsprite/setup_testsprite.sh`), compte de test `testsprite` déjà créé
sur l'application. Procédure et paramètres :
[`testsprite/README_TESTSPRITE.md`](testsprite/README_TESTSPRITE.md).
L'exécution se fait une fois avec la clé API du workspace
stockée hors Git dans `.env` ; les tests et le rapport générés
(`testsprite_tests/`) sont ensuite versionnés et comparés à la suite
principale (WT-53 → WT-62 comme référence).
**Run effectué le 24/12/2026 : 26 tests générés, 24 passed / 2 failed**
(suppression itinéraire TC009/TC011 → WT-65 à confirmer) ; rapport complet
dans `testsprite_tests/testsprite-mcp-test-report.md`.

## Suivi Jira

Projet **WT « Web Tours »** (Scrum) :
`https://ipsas-team-vuq69af4.atlassian.net/projects/WT`

- 7 Epics = les modules (+ plan de test)
- 13 User Stories avec critères d'acceptation et story points
- 30 cas de test (TC-FT/ET/BT/PT) reliés à leurs stories, joués dans le sprint
- Plan de test : **WT-51** · Plan d'exécution et résultats : **WT-52**
- 10 Bugs : **WT-53 → WT-62**

> L'instance Jira ne propose pas les types Xray (Test / Test Plan /
> Test Execution) : l'équivalent natif est utilisé — Epic = plan par module,
> tâche « TC-… » = cas de test relié à sa story, sous le sprint d'exécution.

## Structure du dépôt

```
app/                     application Web Tours (htdocs + cgi-bin Perl)
docker/webtours/         image Apache+Perl (Dockerfile + config port 1080)
docker/jenkins/          image Jenkins (+ Python, plugins, compte admin local)
docker-compose.yml       webtours:1080 + jenkins:8080
Jenkinsfile              pipeline : venv -> vérif app -> pytest -> JUnit
tests/conftest.py        client HTTP reproduisant frames/cookies/jeton
tests/FT|ET|BT|PT/       suite par type de test
tests/selenium/          smoke test navigateur réel
docs/RAPPORT_TESTS.md    rapport complet (plan, exécution, bugs, analyse)
```
