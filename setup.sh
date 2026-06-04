#!/usr/bin/env bash
#
# setup-aidlc-codex.sh
# One-shot setup of AWS Labs AI-DLC workflow for OpenAI Codex integration.
#
# Codex auto-discovers AGENTS.md from the project root, so the whole
# integration is: put core-workflow.md at ./AGENTS.md + drop the detail
# rules at ./.aidlc-rule-details/.
#
# Usage:
#   chmod +x setup-aidlc-codex.sh
#   ./setup-aidlc-codex.sh /path/to/your/project
#
set -euo pipefail

PROJECT_DIR="${1:-.}"
TMP_DIR="$(mktemp -d)"
REPO="awslabs/aidlc-workflows"

echo "==> Resolving latest AI-DLC release..."
ASSET_URL="$(curl -sL "https://api.github.com/repos/${REPO}/releases/latest" \
  | grep -o '"browser_download_url": *"[^"]*"' \
  | head -1 \
  | cut -d'"' -f4)"

if [ -z "${ASSET_URL}" ]; then
  echo "!! Could not resolve release asset (rate limit?). "
  echo "   Download the zip manually from:"
  echo "   https://github.com/${REPO}/releases/latest"
  echo "   then extract aidlc-rules/ into ${TMP_DIR} and re-run the copy steps below."
  exit 1
fi

echo "==> Downloading: ${ASSET_URL}"
curl -sL "${ASSET_URL}" -o "${TMP_DIR}/aidlc.zip"
unzip -q "${TMP_DIR}/aidlc.zip" -d "${TMP_DIR}"

echo "==> Installing rules into ${PROJECT_DIR} for Codex (AGENTS.md convention)..."
mkdir -p "${PROJECT_DIR}"
cp "${TMP_DIR}/aidlc-rules/aws-aidlc-rules/core-workflow.md" "${PROJECT_DIR}/AGENTS.md"
mkdir -p "${PROJECT_DIR}/.aidlc-rule-details"
cp -R "${TMP_DIR}/aidlc-rules/aws-aidlc-rule-details/"* "${PROJECT_DIR}/.aidlc-rule-details/"

echo "==> Cleaning up..."
rm -rf "${TMP_DIR}"

echo ""
echo "Done. Layout:"
echo "  ${PROJECT_DIR}/AGENTS.md                 <- Codex reads this automatically"
echo "  ${PROJECT_DIR}/.aidlc-rule-details/      <- detailed stage rules"
echo ""
echo "Next: open the project in Codex and type:"
echo '  Using AI-DLC, build a simple To-Do REST API.'