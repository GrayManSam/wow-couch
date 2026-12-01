#!/usr/bin/env bash
# Installs wow-couch for the current user: scripts, profiles, addons, GNOME extension, services.
set -euo pipefail
cd "$(dirname "$0")"

# --geforce-now: don't install anything here; build the Mac package for playing WoW Forever on
# GeForce NOW (gfn/: setup + launcher, controller test, guide). Copy the zip to the Mac.
if [[ "${1:-}" == "--geforce-now" || "${1:-}" == "--gfn" ]]; then
  OUT="${2:-dist}"
  mkdir -p "$OUT"
  python3 - "$OUT/wow-couch-gfn.zip" <<'EOF'
import sys, zipfile
from pathlib import Path
files = sorted(p for p in Path("gfn").iterdir() if p.is_file())
with zipfile.ZipFile(sys.argv[1], "w", zipfile.ZIP_DEFLATED) as z:
    for p in files:
        z.write(p, f"wow-couch-gfn/{p.name}")    # keeps the exec bit for the Mac's unzip
print(f"{sys.argv[1]}: " + ", ".join(p.name for p in files))
EOF
  echo "On the Mac: unzip, right-click Setup.command > Open, then read GUIDE.md."
  exit 0
fi
DEFAULT_WOW="$HOME/Games/battlenet/drive_c/Program Files (x86)/World of Warcraft/_forever_"
WOW_DIR="${WOW_DIR:-$DEFAULT_WOW}"

for f in couch pad battlenet xbox-bt-tune audio xbox-headset discord-voice discord-overlay wow-music; do
  install -Dm755 "bin/$f" "$HOME/.local/bin/$f"
done

mkdir -p "$HOME/.config/gameprofile"
for f in profiles/*.cvars; do
  cp -n "$f" "$HOME/.config/gameprofile/" || true      # keep your own tuning if present
done

if [[ -d "$WOW_DIR/Interface/AddOns" ]]; then
  cp -r addons/CouchUI addons/CouchWheels "$WOW_DIR/Interface/AddOns/"
  echo "CouchUI + CouchWheels -> $WOW_DIR/Interface/AddOns"
else
  echo "WoW AddOns folder not found at: $WOW_DIR/Interface/AddOns"
  echo "  copy addons/* there yourself, or rerun with WOW_DIR=/path/to/_forever_"
fi

EXT="$HOME/.local/share/gnome-shell/extensions"
mkdir -p "$EXT"
cp -r gnome-extension/pad-osk@local "$EXT/"
gnome-extensions enable pad-osk@local 2>/dev/null || echo "enable pad-osk@local after logging back in"

mkdir -p "$HOME/.config/systemd/user"
cp systemd/padmode.service systemd/couchmode.service systemd/xbox-headset.service systemd/soloist.service systemd/wow-music-smart.service systemd/wow-music-eq.service "$HOME/.config/systemd/user/"
mkdir -p "$HOME/.config/pipewire/client.conf.d"
mkdir -p "$HOME/.config/easyeffects/output"
for f in easyeffects/*.json; do                        # Couch-TV (dialog, all apps on the TV), WoW
  cp -n "$f" "$HOME/.config/easyeffects/output/" || true
done
cp -n pipewire/client-10-quality.conf "$HOME/.config/pipewire/client.conf.d/10-quality.conf" || true
mkdir -p "$HOME/.config/autostart"
sed "s|@HOME@|$HOME|" autostart/discord-overlay.desktop > "$HOME/.config/autostart/discord-overlay.desktop"
if [[ "$WOW_DIR" != "$DEFAULT_WOW" ]]; then
  mkdir -p "$HOME/.config/systemd/user/couchmode.service.d"
  printf '[Service]\nEnvironment="WOW_DIR=%s"\n' "$WOW_DIR" \
    > "$HOME/.config/systemd/user/couchmode.service.d/wow-dir.conf"
fi
systemctl --user daemon-reload
systemctl --user enable --now padmode.service couchmode.service xbox-headset.service
echo "Installed. Install Easy Controller + Bartender4 in WoW, then log out/in once for the OSK extension."
echo "Music: wow-music playlist <spotify link>; headless player: see README (Spotify Soloist)."
echo "Movable on-screen keyboard: install the GNOME extension GJS OSK (gjsosk@vishram1123.com)."
echo "Headset jack (USB-C / Wireless Adapter): sudo ./headset/install-xone.sh   Discord voice: see README."
