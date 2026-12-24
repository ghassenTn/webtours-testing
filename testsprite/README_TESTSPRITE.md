# Partie plus — Testing avec TestSprite (bonus)

Le professeur a demandé une **partie plus** en testing : l'outil choisi est
**TestSprite** (agent de test IA, serveur MCP
`@testsprite/testsprite-mcp`), en complément de la suite pytest/Selenium
et de Jenkins du projet principal.

## Principe

TestSprite fonctionne dans l'EDI via MCP : à partir d'un **PRD**
(description des besoins) et du code, son IA génère un plan de tests,
produit des tests exécutables (Playwright/Python), les exécute et livre
un rapport (`testsprite_tests/TestSprite_MCP_Test_Report.md`).
Chaque exécution consomme des **crédits** du compte (plan gratuit :
150 crédits/mois) — on lance donc **une** exécution complète, pas des
relances en boucle.

## Ce qui est préparé dans ce dépôt

| Fichier | Rôle |
|---|---|
| `testsprite/PRD_WebTours.md` | PRD prêt à téléverser (modules, stories, règles métier, tarifs) |
| `testsprite/mcp.testsprite.json` | Entrée MCP OpenCode (`{env:TESTSPRITE_API_KEY}`, aucun secret en clair) |
| `testsprite/setup_testsprite.sh` | Vérifie Node + application, ajoute le serveur au `opencode.json` du workspace (sauvegarde `.bak-testsprite`) |
| `testsprite/run-opencode.sh` | Lance OpenCode avec la clé chargée depuis `.env` |
| `.env.example` | Modèle du fichier de clé (`.env` réel gitignored) |
| Compte de test `testsprite` | Compte déjà créé sur l'application (username/mot de passe ci-dessous) |

## Activation (avec la clé API)

1. Obtenir une clé : https://testsprite.com/dashboard →
   *Workspace Settings → Connections → API Keys → New API Key*
   (nom : « Mini-projet Web Tours », expiration 90 jours conseillée).
2. La ranger **hors Git** dans `webtours-testing/.env` :
   `TESTSPRITE_API_KEY=<clé>` (ne jamais committer cette clé —
   elle est déjà couverte par `.gitignore`).
3. Préparer : `bash testsprite/setup_testsprite.sh`
   (vérifie l'application sur le port 1080 — sinon
   `docker compose up -d webtours`).
4. Relancer OpenCode : `bash testsprite/run-opencode.sh`,
   vérifier avec `/mcps` que **testsprite** est *connected*.
5. Dans OpenCode, demander :
   **« Help me test this project with TestSprite »**
   et saisir dans l'interface TestSprite :

   | Paramètre | Valeur |
   |---|---|
   | Type | Frontend (parcours utilisateur) |
   | Portée | Codebase |
   | URL application | `http://127.0.0.1:1080` |
   | Compte de test | username `testsprite` — password `TestSprite123` |
   | PRD | téléverser `testsprite/PRD_WebTours.md` |

## Résultats attendus

TestSprite génère dans `testsprite_tests/` : le PRD normalisé
(`standard_prd.json`), les tests générés (`TC001_….py`, …) et le rapport
(`TestSprite_MCP_Test_Report.md`/`.html`) avec taux de réussite et
analyse des échecs par catégorie (fonctionnel, sécurité, etc.).
Le dossier `testsprite_tests/tmp/` (configuration locale) est gitignored ;
les tests et rapports générés sont versionnés pour le dépôt.

## Correspondance avec le projet principal

- Les cas générés recoupent nos dossiers FT (parcours), ET (erreurs de
  saisie/connexion), BT (limites) et PT (permissions) : on comparera les
  deux suites (pytest manuelle vs génération IA) dans le rapport final.
- Les défauts déjà relevés (WT-53 → WT-62) servent de **référence** :
  un bon run TestSprite doit retrouver au minimum l'administration
  publique (WT-53), l'achat sans compte (WT-54) et les limites de
  passagers/dates (WT-55/56).
- **Hors Jenkins** volontairement : exécution ponctuelle consommant des
  crédits et liée à une clé personnelle — la CI reste la suite
  pytest reproductible du projet principal.

## Limites connues

- L'application tourne en local (`localhost:1080`) : si l'exécution
  TestSprite est entièrement cloud et ne peut pas joindre `localhost`,
  exposer temporairement l'application par un tunnel HTTPS
  (ex. `cloudflared tunnel`) et utiliser son URL publique dans
  l'interface, puis arrêter le tunnel après le run.
- Les applets Java de dates sont obsolètes : les champs date sont
  texte, ce que les parcours générés doivent utiliser.

## Résultats de l'exécution

**Run du 24/12/2026 — terminé.** Bootstrap committé (Frontend/Codebase,
compte `testsprite`, PRD téléversé), plan généré : **26 cas**,
exécution navigateur via tunnel local : **24 passed / 2 failed (92,31 %)**,
13 crédits consommés sur 150 (plan gratuit).

- ❌ **TC009 / TC011** — suppression d'une réservation depuis l'itinéraire :
  réservation toujours affichée / erreur de synchronisation. Non reproduit
  dans la suite principale avec un compte neuf (TC-FT-11) → hypothèse
  compte de test partagé entre cas, ticket **WT-65** (à confirmer).
- ⚠️ **Couverture** : les tests admin (5) et TC025 (même ville/dates passées)
  passent sans vérifier les refus exigés par le PRD → **WT-53, WT-56, WT-57
  non détectés** par ce run. Aucun cas sur les limites passagers (WT-55),
  le paiement invalide (WT-58), la XSS (WT-59) ni la fuite de mot de passe
  dans l'URL (WT-60).
- ✅ **Concordance** avec la suite principale sur l'inscription, les
  validations (username déjà pris, mots de passe non concordants, format
  username, mauvais mot de passe), la recherche, l'achat/facture,
  l'itinéraire vide et le sign off.

Détail par exigence, analyses et métriques :
[`testsprite_tests/testsprite-mcp-test-report.md`](../testsprite_tests/testsprite-mcp-test-report.md)
(tests Playwright Python générés : `testsprite_tests/TC*.py`).
Suivi Jira : story WT-63, cas bonus WT-64, bug à confirmer WT-65.
