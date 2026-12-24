#!/usr/bin/env bash
# Lance OpenCode avec la clé TestSprite chargée depuis webtours-testing/.env
set -u
REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"
if [ -f "$REPO_DIR/.env" ]; then
  set -a
  # shellcheck disable=SC1091
  . "$REPO_DIR/.env"
  set +a
fi
if [ -z "${TESTSPRITE_API_KEY:-}" ]; then
  echo "ATTENTION: TESTSPRITE_API_KEY absente de $REPO_DIR/.env — TestSprite sera en erreur d'authentification."
fi
cd "$REPO_DIR/.." || exit 1
exec opencode "$@"
