<p align="center">
  <img src="docs/assets/banner.png" alt="wow-couch: pixel art of a TV showing green hills, a couch with a game controller floating above it, a Steam Deck in its dock with a cable to the TV, and a MacBook streaming from a cloud" width="760">
</p>

# wow-couch

**Play World of Warcraft: Forever from the couch: on a Linux PC, a Steam Deck or a Mac.**

wow-couch turns a gaming setup into a couch setup and back, by itself. Plug the laptop into
the TV, or drop the Steam Deck in its dock, and WoW gets TV graphics, the controller UI, the
sound on the TV and a controller-friendly desktop. Go back to the desk, or pick the Deck up,
and you're on keyboard + mouse or the handheld screen again. A Mac plays the same game through
GeForce NOW with a Bluetooth controller.

Everything runs on your own machines with the game's own gamepad mode, a few small scripts
and three WoW addons. There's no account, no service and no telemetry.

![couch on a Steam Deck: docked to a TV with keyboard + mouse it picks TV graphics and the keyboard UI; in the hand, Deck-screen graphics and the controller UI](docs/assets/deck-status.svg)

> A personal project. The Linux PC setup is played daily on Fedora 43 + GNOME 49. The Steam
> Deck and Mac setups are new and still need a first test on the real hardware (each README
> lists what to check). Commands and file formats can change.

## Contents

- [Install](#install)
- [How it switches](#how-it-switches)
- [Controls](#controls)
- [What each setup can do](#what-each-setup-can-do)
- [The addons](#the-addons)
- [Sound, music and voice](#sound-music-and-voice)
- [Safety and privacy](#safety-and-privacy)
- [Command reference](#command-reference)
- [Where things are kept](#where-things-are-kept)
- [Development](#development)

## Install

You need World of Warcraft: Forever (a WoW subscription or Game Time) and one of these:

| You play on | You also need | Install | Full guide |
| --- | --- | --- | --- |
| **Linux laptop or PC** with a TV | GNOME 49, PipeWire, Python 3.11+, Battle.net under GE-Proton + umu-launcher, an Xbox controller | `./install.sh` | [README-linux.md](README-linux.md) |
| **Steam Deck**, in the hand or docked | SteamOS 3.x, Battle.net as a non-Steam game in Proton | `./install.sh --steam-deck` on the Deck | [steamdeck/README.md](steamdeck/README.md) |
| **Mac** with GeForce NOW | a GeForce NOW Performance or Ultimate membership, a Bluetooth controller | `./install.sh --geforce-now` builds a zip for the Mac | [gfn/README.md](gfn/README.md) |

```sh
git clone https://github.com/GrayManSam/wow-couch && cd wow-couch
./install.sh                 # Linux PC
./install.sh --steam-deck    # Steam Deck (Desktop Mode, Konsole)
./install.sh --geforce-now   # Mac: writes dist/wow-couch-gfn.zip; copy it to the Mac
couch                        # PC and Deck: what it sees and what it will do
```

`couch` lists the screens, the controller, keyboard and mouse it found, which profile is on,
and the graphics the next launch gets. On the Mac, `wow-gfn doctor` checks the controller,
the Wi-Fi band and the GeForce NOW app.

Nothing needs root except two optional one-time scripts on the PC: the controller's udev rule
(`xbox-bt-tune`) and the `xone` driver for a headset in the controller's jack. The Steam Deck
install stays in `/home/deck`, so SteamOS updates don't touch it.

## How it switches

Three things decide the setup, on the PC and the Deck alike:

| | It looks at | It changes |
| --- | --- | --- |
| **The screen** | PC: a TV plugged in, from its EDID (100 cm+ wide or "TV" in its name). Deck: a display on the dock | TV graphics (render scale, FPS cap, vsync), and on the PC the screen layout and the sound |
| **The controls** | PC: an Xbox controller connected. Deck: an Xbox pad, or keyboard + mouse on the dock, or the Deck's own controls | Controller UI (Easy Controller, wheels, gamepad interface) or keyboard + mouse UI (Bartender4, desk keybinds) |
| **What you use, in game** | CouchUI watches the controller come and go (PC) or which input you actually use (Deck) | Offers to switch the UI, one reload |

The screen and the controls are separate on purpose. Keyboard + mouse on the TV is fine, and
so is a controller at the desk.

**Before the game starts**, `couch wow-prep` writes the graphics and the input settings into
WoW's `Config.wtf` and turns addons on or off in each character's `AddOns.txt`. On the PC
the `battlenet --wow` launcher runs it. On the Deck, Steam's launch option `deck-wow` does.

**While you play**, CouchUI switches the UI live when the controller connects or goes, and on
the Deck it also re-applies the graphics when you dock or undock.

**On the PC desktop**, the `couchmode` service moves the picture to the TV (TV only while the
lid is closed or WoW runs), sets each TV up from its EDID (native resolution, the highest
refresh the HDMI link carries, HDR, full RGB, underscan) and puts the sound on the TV with a
dialog-friendly EQ. `pad` lets the controller drive GNOME: pointer, clicks, scrolling and an
on-screen keyboard.

## Controls

WoW Forever has its own gamepad UI (*Options > Gameplay > Gamepad*). wow-couch builds on it
and never on ConsolePort, which taints Forever's gamepad UI and is switched off every launch.

| Layer | What it gives you |
| --- | --- |
| Forever's gamepad UI | Movement, camera, soft targeting, action bars on the D-pad and face buttons, layers on LT / RT / LT+RT |
| **Easy Controller** (addon) | Radial wheels, more layers, an on-screen keyboard |
| **CouchWheels** | Fills Easy Controller's wheels with every spell, ability and profession you know, and keeps them current |
| **CouchUI** | A Social wheel (invite, inspect, trade, follow on your target), Hunter and Emote wheels, a quest-item button, auto bag sort, and `/couch help`, a live map of every button |
| **Steam Deck template** | Back buttons L4 / R4 / L5 = LT / RT / LT+RT, R5 = right click; right trackpad = mouse cursor, left trackpad = mouse wheel |
| **Mac + PowerA pad** | The back buttons copy a face button (the Mac README recommends Jump and your main attack) |

At the desk, CouchUI sets sensible keyboard binds once (`/couch binds undo` puts yours back)
and keeps the keyboard and controller binds of each profile apart.

## What each setup can do

| | Linux PC | Steam Deck | Mac + GeForce NOW |
| --- | --- | --- | --- |
| TV graphics when on the TV | yes, from the TV's EDID | yes, on the dock | GeForce NOW streams at your settings |
| Controller UI vs keyboard + mouse UI | follows the controller | follows the hardware and what you use | WoW's own gamepad mode |
| Live switch while playing | controller connects / goes | dock / undock, keyboard / pad used | no |
| CouchUI, CouchWheels | yes | yes | no: only NVIDIA's addon list |
| Screen layout and TV setup | wow-couch does it | gamescope does it | macOS |
| Sound on the TV, couch EQ | yes | SteamOS routes it, no EQ | macOS |
| Controller drives the desktop | `pad` | Steam does it | no |
| Spotify smart music, Discord voice, room lights | yes | no | no |
| Tested on the real hardware | daily | not yet | not yet |

## The addons

Three addons come with wow-couch. `install.sh` copies them into WoW's `Interface/AddOns`:

- **CouchUI**: the profile switcher and the controller extras listed above. One Edit Mode
  layout per profile ("Couch" and "Desk"), with its own chat font and UI scale. `/couch` shows
  the status and every command.
- **CouchWheels**: fills Easy Controller's wheels.
- **CouchDeck**: a marker with no code of its own. `couch` turns it on only on a Steam Deck so
  CouchUI knows to follow the input you use. Steam Input always shows WoW a controller there.

From CurseForge or Wago you install **Easy Controller** (controller UI) and **Bartender4**
(keyboard UI). These are switched on for every character when installed: Auctionator, Pawn,
Questie + QuestieDB, TomTom and GTFO. CouchLights from
[govee-wow](https://github.com/GrayManSam/govee-wow) is switched on too.

## Sound, music and voice

These are on the Linux PC only:

- **Couch sound for everything on the TV.** The EasyEffects presets `Couch-TV` and
  `Couch-TV-Night` (23:00–07:00) lift dialog, cut boom and even out loud and quiet. WoW
  sessions get their own `WoW` preset.
- **Headset in the controller's jack** (USB-C or the Xbox Wireless Adapter, with the `xone`
  driver). Sound plays on the TV and the headset at once, like an Xbox, and the headset mic
  becomes the default input.
- **Spotify in the background** (`wow-music`). Your playlist plays while WoW runs. In smart
  mode it reads the combat log and picks calm, steady or intense songs like a game's own music
  engine. A per-output EQ follows wherever Spotify plays. It uses Spotify Soloist, the official
  headless player.
- **Discord voice from the controller** (`discord-voice`). Hold **Share** to join or leave,
  double tap to mute, triple tap to deafen. It goes through Discord's local RPC as your own
  Discord application, with no user token.

## Safety and privacy

- **No account and no telemetry.** Nothing reports anywhere. The only network traffic is what
  you set up: Spotify (wow-music), Discord's local RPC (discord-voice), the Govee lights on
  your LAN, and GeForce NOW on the Mac.
- **Your logins stay where they are.** Battle.net, Steam, Spotify and Discord keep their own
  sign-ins. wow-couch never reads a password or a credential file. The Spotify key and the
  Discord app secret you add are kept in files only you can read.
- **WoW's files are edited carefully.** Only `Config.wtf` (keeping its CRLF line endings) and
  each character's `AddOns.txt` are changed, and only before the game starts. Old combat logs are pruned
  before each launch (the 3 newest stay, and the newest always stays).
- **The game's rules come first.** The addons use only Blizzard's addon API and report
  anything WoW blocks (`CouchUIDB.blocked`). Guild invites can't come from an addon, so the
  Recruit button only targets a player. The invite is typed only when you press it.
- **Root is opt-in and one-time.** Only `xbox-bt-tune` (a udev rule) and
  `headset/install-xone.sh` (a DKMS driver, with `--uninstall`) need sudo, and only on the PC.
  The Steam Deck and Mac installs never ask for it.
- **Wine is protected from itself.** The screen layout never changes while Battle.net or WoW
  runs (Wine crashes on a monitor reconfigure). Every launcher step is time-limited and can
  never block the game.

## Command reference

| Command | What it does |
| --- | --- |
| `couch` | Status: profile, screens or dock, controller / keyboard / mouse, TV plan, next launch |
| `couch on \| off \| auto` | Force couch (docked) or desk (handheld), or follow the hardware again |
| `couch input controller \| desk \| auto` | Force WoW's UI, or follow the hardware again |
| `couch wow-prep` | Write graphics, input and addons for the next launch (the launchers run it) |
| `couch display`, `couch wow-display start \| stop` | PC: re-apply the screen rule; TV only while WoW runs |
| `couch underscan on \| off \| auto`, `couch sound auto \| day \| night \| off` | PC: picture fit and sound preset for this TV |
| `couch platform auto \| steamdeck \| pc`, `couch --steam-deck ...` | Steam Deck mode by hardware, forced, or for one command |
| `battlenet --wow`, `battlenet --kill` | PC: launch straight into WoW Forever; stop everything |
| `deck-wow %command%` | Deck: Steam launch option that runs `couch wow-prep` first |
| `pad`, `pad keys`, `pad status` | PC: controller drives the desktop (or hold the Xbox button 1 s); button map |
| `audio wow doctor`, `audio headset test` | PC: check the sound chain and the headset |
| `wow-music playlist URL`, `wow-music mode smart \| random`, `wow-music eq` | PC: what plays, how it picks, the EQ in use |
| `discord-voice setup`, `discord-voice toggle` | PC: connect once; join or leave voice |
| `wow-gfn`, `wow-gfn doctor`, `wow-gfn test` | Mac: start GeForce NOW and stay awake; checks; controller test |
| `/couch`, `/couch help` | In game: status and commands; the live controller map |
| `/couch mode controller \| desk \| auto`, `/couch deck on \| off` | In game: switch the UI; the Deck's live graphics switch |

Every script prints its usage when given an argument it doesn't know. In game, `/couch` lists all
of CouchUI's commands.

## Where things are kept

| What | Where |
| --- | --- |
| Profiles and switches (`wow-couch.cvars`, `wow-desk.cvars`, `wow-handheld.cvars`, `override`, `input`, `platform`, `wow-dir`) | `~/.config/gameprofile/` |
| Per-TV overrides (resolution, max-hz, scale, hdr, rgb-range, link-mhz, underscan) | `~/.config/gameprofile/tv-<key>` or `tvs/<tv id>/<key>` |
| Screen layouts, Deck launch log | `~/.cache/couch/` (`deck-wow.log`) |
| Battle.net launch log | `~/.cache/battlenet/launch.log` |
| Music settings, Soloist key | `~/.config/wow-music/` (`config.json`, `soloist.env`, mode 600) |
| Discord server, Bluetooth audio devices, games that pause `pad` | `~/.config/discord-voice/server`, `~/.config/wow-audio/bt-devices`, `~/.config/padmode/games` |
| Services | `~/.config/systemd/user/` (`couchmode`, `padmode`, `xbox-headset`, `soloist`, `wow-music-*`; Deck: `couchmode-deck`) |
| WoW settings and addons it changes | `_forever_/WTF/Config.wtf`, `WTF/Account/*/*/*/AddOns.txt`; CouchUI keeps its own in `CouchUIDB` |
| Steam Deck controller template | `~/.local/share/Steam/controller_base/templates/` |
| Mac | `~/Applications/wow-couch-gfn/`, `~/.config/wow-couch-gfn/config`, `~/Applications/WoW Couch.app` |

## Development

```sh
git clone https://github.com/GrayManSam/wow-couch && cd wow-couch
python3 -I bin/couch --steam-deck            # try Deck mode on any Linux machine
python3 -I bin/couch --dry-run display       # check a screen layout without applying it
battlenet --wow --dry-run                    # log the launch sequence without starting anything
python3 docs/assets/make_banner.py           # redraw the banner (Pillow)
python3 docs/assets/make_screens.py          # redraw the terminal picture (Rich)
```

The scripts use only Python's standard library and bash, and the Mac package uses only what
macOS ships (bash 3.2, no Python). The terminal picture runs the real `couch` with made-up
hardware in a temporary home, so it never shows a real device or path. Keep CouchUI's
`## Version` in step with its changes. The [roadmap](ROADMAP.md) plans native Windows and
macOS versions.

MIT licensed. World of Warcraft is a trademark of Blizzard Entertainment. wow-couch is
independent and not affiliated with or endorsed by Blizzard, Valve, NVIDIA, Microsoft, Spotify,
Discord or the Easy Controller / Bartender4 authors; their addons are not included here.
