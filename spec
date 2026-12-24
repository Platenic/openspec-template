#!/usr/bin/env sh
set -eu

if command -v openspec-spec >/dev/null 2>&1; then
  exec openspec-spec "$@"
fi

cat >&2 <<'EOF'
ERROR: 'openspec-spec' CLI is not installed on PATH.

Install openspec-guard (zero runtime dependencies, Python 3.10+):
  VENV="${XDG_DATA_HOME:-$HOME/.local/share}/openspec-guard/venv"
  python3 -m venv "$VENV"
  "$VENV/bin/pip" install --upgrade "git+https://github.com/Platenic/openspec-guard.git@v1"
  mkdir -p "$HOME/.local/bin"
  for bin in openspec-guard openspec-spec openspec-semantic-audit openspec-configure-ruleset; do
    ln -sf "$VENV/bin/$bin" "$HOME/.local/bin/$bin"
  done

Or with pipx:
  pipx install "git+https://github.com/Platenic/openspec-guard.git@v1"
EOF
exit 127
