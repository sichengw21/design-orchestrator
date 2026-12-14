#!/usr/bin/env bash
set -euo pipefail
base="$(cd "$(dirname "$0")" && pwd)"
dest="$HOME/.agents/skills/design-orchestrator"
config="${CODEX_HOME:-$HOME/.codex}/AGENTS.md"
mkdir -p "$(dirname "$dest")" "$(dirname "$config")"
backup="$(mktemp -d "$HOME/.design-orchestrator-backup.XXXXXX")"
if [ -e "$dest" ]; then cp -R "$dest" "$backup/skill"; fi
if [ -e "$config" ]; then cp -p "$config" "$backup/AGENTS.md"; fi
# Copy only package-owned files; preserve other files in existing skill directory.
mkdir -p "$dest"
cp -R "$base/design-orchestrator/." "$dest/"
# Replace only our marked block; preserve all other configuration.
python3 - "$config" "$base/AGENTS-design-snippet.md" <<'PY2'
from pathlib import Path
import sys,re
p,s=map(Path,sys.argv[1:]); old=p.read_text() if p.exists() else ''; new=s.read_text().strip()
pattern=r'(?ms)^<!-- design-orchestrator-v2:start -->.*?^<!-- design-orchestrator-v2:end -->[ \t]*\n?'
old=re.sub(pattern,'',old)
# Remove exact known V1 activation block only, if present.
v1='## Design workflow\nFor any website, frontend, UI, UX, visual design, redesign, refinement, responsive or design-system request, activate the `design-orchestrator` skill before implementation. Classify intent, surface, scope and complexity; load only relevant installed skills; scale research and validation to the task. Preserve scope and functionality. Follow project-specific instructions and disclose unavailable tools or unverified results. For audit-only requests, do not modify code.'
old=old.replace(v1,'')
p.write_text(old.rstrip()+'\n\n'+new+'\n')
PY2
printf 'Installed: %s\nGlobal instructions: %s\nBackup: %s\nStart a new Codex session to verify activation.\n' "$dest" "$config" "$backup"
