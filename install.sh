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
  echo "On the Mac: unzip, right-click Setup.command > Open, then read README.md."
  exit 0
fi
# --steam-deck: install on a Steam Deck (SteamOS). Everything lands in $HOME (the read-only
# system is never touched, survives SteamOS updates, no sudo): couch (docked/handheld switch)
# + its service, deck-wow (Steam launch option), the WoW profiles, the addons into the WoW
# folder of the Battle.net non-Steam game, and the Steam Input layout. The GNOME/PipeWire
# pieces (pad, audio, headset, music EQ) are skipped: Steam drives the desktop and the sound.
# Also works on another PC to try Deck mode (`couch platform steamdeck` is set then).
if [[ "${1:-}" == "--steam-deck" || "${1:-}" == "--deck" ]]; then
  SUB="drive_c/Program Files (x86)/World of Warcraft/_forever_"
  if [[ -z "${WOW_DIR:-}" ]]; then                      # newest non-Steam prefix with WoW in it
    WOW_DIR=$(ls -dt "$HOME"/.local/share/Steam/steamapps/compatdata/*/pfx/"$SUB" 2>/dev/null | head -1)
  fi
  install -Dm755 bin/couch "$HOME/.local/bin/couch"
  install -Dm755 bin/deck-wow "$HOME/.local/bin/deck-wow"
  mkdir -p "$HOME/.config/gameprofile"
  for f in profiles/*.cvars; do
    cp -n "$f" "$HOME/.config/gameprofile/" || true
  done
  grep -qsE 'Jupiter|Galileo' /sys/class/dmi/id/product_name \
    || echo steamdeck > "$HOME/.config/gameprofile/platform"
  if [[ -n "${WOW_DIR:-}" && -d "$WOW_DIR/Interface/AddOns" ]]; then
    cp -r addons/CouchUI addons/CouchWheels addons/CouchDeck "$WOW_DIR/Interface/AddOns/"
    printf '%s\n' "$WOW_DIR" > "$HOME/.config/gameprofile/wow-dir"
    echo "CouchUI + CouchWheels + CouchDeck -> $WOW_DIR/Interface/AddOns"
  else
    echo "WoW not found in a Steam prefix yet. Install it first (steamdeck/README.md, step 1),"
    echo "  log in once, then run this again (or WOW_DIR=/path/to/_forever_ $0 --steam-deck)."
  fi
  # Steam Input layout: offered as a template for every game (Controller settings > Browse
  # Configs > Templates). Steam reads the folder at start: restart Steam / reboot once.
  TPL="$HOME/.local/share/Steam/controller_base/templates"
  if [[ -d "$HOME/.local/share/Steam" ]]; then
    mkdir -p "$TPL"
    cp steamdeck/controller_neptune_wow_couch.vdf "$TPL/"
    echo "Steam Input template 'WoW Couch (Deck)' -> $TPL (restart Steam to see it)"
  fi
  mkdir -p "$HOME/.config/systemd/user"
  cp systemd/couchmode-deck.service "$HOME/.config/systemd/user/"
  if [[ -n "${WOW_DIR:-}" && "$WOW_DIR" != *"/compatdata/"* ]]; then
    mkdir -p "$HOME/.config/systemd/user/couchmode-deck.service.d"
    printf '[Service]\nEnvironment="WOW_DIR=%s"\n' "$WOW_DIR" \
      > "$HOME/.config/systemd/user/couchmode-deck.service.d/wow-dir.conf"
  fi
  systemctl --user daemon-reload
  systemctl --user enable --now couchmode-deck.service
  "$HOME/.local/bin/couch" || true
  echo
  echo "Steam: Battle.net > Properties > Launch Options:"
  echo "  ~/.local/bin/deck-wow %command% --exec=\"launch WoWF\""
  echo "Then: Compatibility = GE-Proton or Proton Experimental, Controller layout = 'WoW Couch (Deck)'."
  echo "Addons to install in WoW: Easy Controller (+ Questie etc.). Full steps: steamdeck/README.md"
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
  cp -r addons/CouchUI addons/CouchWheels addons/CouchDeck "$WOW_DIR/Interface/AddOns/"
  echo "CouchUI + CouchWheels + CouchDeck -> $WOW_DIR/Interface/AddOns"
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
