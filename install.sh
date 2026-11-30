#!/usr/bin/env bash
# Install or remove Omarchy Font Harmony.
set -euo pipefail

ROOT=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
BIN_DIR="${OMARCHY_FONT_HARMONY_BIN_DIR:-$HOME/.local/bin}"
BIN="$BIN_DIR/omarchy-font-harmony"
MENU_FILE="${OMARCHY_FONT_HARMONY_MENU_FILE:-$HOME/.config/omarchy/extensions/omarchy-menu.jsonc}"

usage() {
  cat <<'EOF'
Usage: ./install.sh [--uninstall]

  --uninstall   Restore the previous fonts, remove the menu rows and the script.
EOF
}

require() {
  local cmd
  for cmd in "$@"; do
    if ! command -v "$cmd" >/dev/null 2>&1; then
      echo "Missing dependency: $cmd" >&2
      exit 1
    fi
  done
}

uninstall() {
  if [[ -x $BIN ]]; then
    "$BIN" off >/dev/null 2>&1 || true
  elif [[ -x $ROOT/bin/omarchy-font-harmony ]]; then
    "$ROOT/bin/omarchy-font-harmony" off >/dev/null 2>&1 || true
  fi

  if [[ -f $MENU_FILE ]]; then
    python3 "$ROOT/lib/menu_edit.py" remove "$MENU_FILE"
  fi

  rm -f "$BIN"
  rm -rf "${XDG_STATE_HOME:-$HOME/.local/state}/omarchy/font-harmony"

  cat <<EOF
Removed Omarchy Font Harmony.

The downloaded font files are still in:
  ~/.local/share/fonts/harmonyos-sans

To delete them as well:
  rm -rf ~/.local/share/fonts/harmonyos-sans ~/.cache/omarchy-font-harmony
  fc-cache -f
EOF
}

if [[ ${1:-} == "--uninstall" ]]; then
  require python3
  uninstall
  exit 0
elif [[ ${1:-} == "-h" || ${1:-} == "--help" ]]; then
  usage
  exit 0
elif [[ -n ${1:-} ]]; then
  usage >&2
  exit 2
fi

require python3 curl unzip fc-cache gsettings omarchy

install -d "$BIN_DIR"
install -m 755 "$ROOT/bin/omarchy-font-harmony" "$BIN"

mkdir -p "$(dirname "$MENU_FILE")"
if [[ ! -f $MENU_FILE ]]; then
  printf '{\n}\n' >"$MENU_FILE"
fi
cp -f "$MENU_FILE" "$MENU_FILE.bak.$(date +%s)"

python3 "$ROOT/lib/menu_edit.py" add "$MENU_FILE" "$BIN"

cat <<EOF
Installed Omarchy Font Harmony.

Open  Omarchy menu -> Appearance -> 使用鸿蒙字体

The first click downloads the official HarmonyOS Sans package (~22 MB) from
Huawei, verifies its SHA-256, and installs it under ~/.local/share/fonts
without root. No font files are redistributed by this repository.

CLI:
  $BIN on|off|toggle|status|install
EOF
