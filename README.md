# wow-couch

Play **World of Warcraft: Forever** from the couch. Plug into the TV and everything switches to
a controller setup by itself (graphics, UI, controls, sound). Go back to the desk and you're on
keyboard + mouse again.

## Pick your setup

| You play on | Read | Install |
|---|---|---|
| **Linux laptop / PC** (Fedora + GNOME) with a TV and an Xbox controller | [README-linux.md](README-linux.md) | `./install.sh` |
| **Steam Deck** (SteamOS), in the hand or docked to a TV, with the Deck's controls, an Xbox controller or keyboard + mouse | [steamdeck/README.md](steamdeck/README.md) | `./install.sh --steam-deck` on the Deck |
| **Mac + GeForce NOW** with a Bluetooth controller (Switch, Xbox, PlayStation) | [gfn/README.md](gfn/README.md) | `./install.sh --geforce-now` builds a zip for the Mac |

Each README covers its setup from start to finish.

## What switches where

| | Linux PC | Steam Deck | Mac + GeForce NOW |
|---|---|---|---|
| TV graphics when on the TV | yes (from the TV's EDID) | yes (dock detected) | GeForce NOW streams at your settings |
| Controller UI vs keyboard + mouse UI | follows the controller | follows what's connected and what you use | WoW's own gamepad mode |
| CouchUI / CouchWheels addons | yes | yes | no (only NVIDIA's addon list) |
| Screens, sound, desktop by controller | wow-couch does it | gamescope + SteamOS do it | macOS |
| Spotify smart music, Discord voice, lights | yes | no | no |

## Repository

```
bin/            Linux PC tools (couch, pad, battlenet, audio, wow-music, ...) + deck-wow
addons/         CouchUI, CouchWheels, CouchDeck (WoW addons, all setups that can load addons)
profiles/       WoW CVars per profile (couch, desk, handheld)
steamdeck/      Steam Deck README + Steam Input template
gfn/            Mac + GeForce NOW package (setup, helper, controller test, README)
systemd/ easyeffects/ pipewire/ gnome-extension/ headset/ autostart/   Linux PC pieces
ROADMAP.md      plan for native Windows / macOS
```

## License

MIT. World of Warcraft is a trademark of Blizzard Entertainment. This project is not
affiliated with or endorsed by Blizzard, Valve, NVIDIA, Microsoft, or the Easy Controller /
Bartender4 authors; their addons are not included here.
