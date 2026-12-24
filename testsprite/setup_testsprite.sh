#!/usr/bin/env bash
# Partie plus — configuration TestSprite pour ce workspace OpenCode.
#
# Usage :
#   1. Renseigner la clé dans webtours-testing/.env :
#        TESTSPRITE_API_KEY=<clé testsprite.com/dashboard>
#   2. Lancer :  bash testsprite/setup_testsprite.sh
#   3. Relancer OpenCode avec la clé chargée :
#        bash testsprite/run-opencode.sh
#   4. Dans OpenCode, demander : « Help me test this project with TestSprite »
#
# Le script : vérifie Node/npx et l'application (port 1080), ajoute le
# serveur MCP "testsprite" dans le opencode.json du workspace parent
# (la clé reste référencée par {env:...}, jamais écrite en clair dans un
# fichier versionné), et rappelle les paramètres à saisir dans l'UI
# TestSprite. Idempotent : relançable sans danger.
set -u

REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"
WORKSPACE_DIR="$(dirname "$REPO_DIR")"
ENV_FILE="$REPO_DIR/.env"
CONFIG_FILE="$WORKSPACE_DIR/opencode.json"
BASE_URL="${WT_BASE_URL:-http://127.0.0.1:1080}"

echo "== Vérifications =="
command -v node >/dev/null || { echo "ERREUR: Node.js introuvable (requis par TestSprite)."; exit 1; }
command -v npx  >/dev/null || { echo "ERREUR: npx introuvable."; exit 1; }
echo "Node $(node --version) OK"

if curl -fsS -o /dev/null --max-time 5 "$BASE_URL/WebTours/index.htm"; then
  echo "Application Web Tours joignable sur $BASE_URL OK"
else
  echo "ATTENTION: application injoignable sur $BASE_URL"
  echo "           Lancer d'abord : cd $REPO_DIR && docker compose up -d webtours"
fi

echo "== Clé API =="
if [ -f "$ENV_FILE" ] && grep -q '^TESTSPRITE_API_KEY=..*' "$ENV_FILE"; then
  echo "TESTSPRITE_API_KEY présente dans $ENV_FILE (valeur masquée)"
else
  echo "Clé absente. Créer le fichier $ENV_FILE avec :"
  echo "  TESTSPRITE_API_KEY=<votre clé>"
  echo "(obtenue sur https://testsprite.com/dashboard ->"
  echo " Workspace Settings -> Connections -> API Keys -> New API Key)"
  [ -f "$ENV_FILE" ] || printf 'TESTSPRITE_API_KEY=\nWT_BASE_URL=http://127.0.0.1:1080\n' > "$ENV_FILE"
  echo "Renseigner la clé dans $ENV_FILE puis relancer ce script."
  exit 1
fi

echo "== Configuration OpenCode ($CONFIG_FILE) =="
python3 - "$CONFIG_FILE" <<'PY'
import json, pathlib, shutil, sys
cfg_path = pathlib.Path(sys.argv[1])
cfg = json.loads(cfg_path.read_text(encoding="utf-8")) if cfg_path.exists() else {}
backup = cfg_path.with_suffix(".json.bak-testsprite")
if cfg_path.exists():
    shutil.copy2(cfg_path, backup)
mcp = cfg.setdefault("mcp", {}).setdefault("servers", {})
mcp["testsprite"] = {
    "type": "local",
    "command": ["npx", "-y", "@testsprite/testsprite-mcp@latest"],
    "environment": {"API_KEY": "{env:TESTSPRITE_API_KEY}"},
    "timeout": {"startup": 120000},
}
cfg.setdefault("$schema", "https://opencode.ai/config.json")
cfg_path.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Serveur 'testsprite' ajouté (sauvegarde: {backup.name}). Autres serveurs inchangés.")
PY

echo "== Paramètres à saisir dans l'interface TestSprite =="
cat <<EOF
  Type de test     : Frontend (parcours utilisateur de l'interface)
  Portée (Scope)   : Codebase
  URL              : $BASE_URL
  Compte de test   : username=testsprite  password=TestSprite123
                     (compte déjà créé sur l'application locale)
  PRD à téléverser : testsprite/PRD_WebTours.md
EOF
echo "Termine. Relancer OpenCode avec : bash testsprite/run-opencode.sh"
