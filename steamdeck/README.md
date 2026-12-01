<p align="center">
  <img src="../docs/assets/banner.png" alt="wow-couch: pixel art of a TV, a couch with a controller, a Steam Deck in its dock with a cable to the TV, and a MacBook" width="760">
</p>

# wow-couch for Steam Deck

**WoW Forever in the hand, or docked to the TV, and it switches by itself.**

Pick the Deck up and WoW gets Deck-screen graphics and the controller UI on the Deck's own
controls. Drop it in the dock and it gets TV graphics. Play there with the Deck, an Xbox
controller, or a keyboard and mouse: the UI follows what you use, as on the laptop. A
Steam Input layout puts the back buttons and trackpads to work, and everything installs into
your home folder, so SteamOS updates leave it alone.

![couch on a Steam Deck: docked to a TV with keyboard + mouse it picks TV graphics and the keyboard UI; in the hand, Deck-screen graphics and the controller UI](../docs/assets/deck-status.svg)

> New and not tested on a real Deck yet. It was checked on Linux with made-up hardware. On the
> first real run, check four things: Steam lists the controller template; docking mid-game
> switches the graphics (Game Resolution = Native); using the pad in keyboard mode offers
> controller mode; and `couch` shows the service running. Using a Linux PC or a Mac instead?
> See [../README-linux.md](../README-linux.md) or [../gfn/README.md](../gfn/README.md).

## Contents

- [Install](#install)
- [How it switches](#how-it-switches)
- [Controls](#controls)
- [Performance and battery](#performance-and-battery)
- [Troubleshooting](#troubleshooting)
- [Command reference](#command-reference)
- [Where things are kept](#where-things-are-kept)
- [What doesn't come along from the PC](#what-doesnt-come-along-from-the-pc)

## Install

You need a Steam Deck LCD or OLED on SteamOS 3.x and a WoW subscription or Game Time. For the
TV you need a dock or USB-C hub with HDMI or DP. An Xbox controller and a keyboard and mouse
(USB or Bluetooth) are optional.

### 1. Battle.net and WoW (Desktop Mode, once)

1. Hold the power button and choose **Switch to Desktop**. Download `Battle.net-Setup.exe` in
   the browser.
2. In Steam, choose **Games > Add a Non-Steam Game to My Library > Browse**. Set the file type
   to *All files*, then pick and add the setup file.
3. Under the shortcut's **Properties > Compatibility**, force **Proton Experimental**, or
   **GE-Proton** via ProtonUp-Qt from Discover. Proton 9 gets *"Battle.net Agent went to
   sleep"*.
4. Start the shortcut, install Battle.net, log in, and install **WoW Forever**.
5. Edit the same shortcut; don't add a new one. Point it at the installed launcher, with quotes
   around both fields. `<id>` is the newest folder in `compatdata`.
   - **Target:** `"/home/deck/.local/share/Steam/steamapps/compatdata/<id>/pfx/drive_c/Program Files (x86)/Battle.net/Battle.net Launcher.exe"`
   - **Start In:** the folder it's in
6. In Battle.net's settings, set *When I launch a game* to **Exit Battle.net completely**.

### 2. Addons

Install these into `.../_forever_/Interface/AddOns`, from CurseForge or Wago in Desktop Mode:

- **Easy Controller** for the controller UI, and **Bartender4** for the keyboard + mouse UI.
- Optional: Questie (+ QuestieDB), Auctionator, Pawn, TomTom and GTFO. `couch` turns them on
  for every character.

Don't use ConsolePort. It breaks Forever's own gamepad UI, and `couch` switches it off at
every launch.

### 3. wow-couch (Desktop Mode, Konsole)

```sh
git clone https://github.com/GrayManSam/wow-couch && cd wow-couch
./install.sh --steam-deck
couch
```

This needs no sudo and no `steamos-readonly`. It installs:

- `couch` and its `couchmode-deck` service
- the `deck-wow` launch helper
- the WoW profiles
- the Steam Input template
- CouchUI, CouchWheels and CouchDeck, copied into the WoW folder it finds in the Steam prefix

`couch` then shows the Deck model, what it's docked to, the keyboard, mouse and Xbox pad it
sees, the WoW folder and the next launch's graphics. If more than one prefix has WoW in it,
set the folder: `WOW_DIR=/path/to/_forever_ ./install.sh --steam-deck`. To update, run
`git pull`, then the same install again.

### 4. Steam shortcut settings

**Properties > Launch Options:**

```
~/.local/bin/deck-wow %command% --exec="launch WoWF"
```

`deck-wow` runs `couch wow-prep` for how the Deck is set up right now, then starts Battle.net,
which goes straight into WoW Forever. Leave out `--exec=...` to get the Battle.net window.

**Properties > Game Resolution = Native.** This lets WoW render for the TV when docked. With
the default, gamescope keeps WoW at 1280x800 and stretches it.

### 5. Controller layout

Restart Steam once. In Game Mode, open the shortcut's **controller icon > Edit Layout >
Browse Layouts > Templates > "WoW Couch (Deck)"**. See [Controls](#controls) for what it does.

## How it switches

| | In the hand | Docked, with a controller | Docked, with keyboard + mouse |
| --- | --- | --- | --- |
| Graphics | `handheld`: 1280x800, 66% render + FSR, quality 5, vsync off, 45 FPS cap | `couch`: ~1600 px wide render upscaled to the TV, vsync, 60 FPS | Same as with a controller |
| WoW UI | Controller: Forever's gamepad UI, Easy Controller, CouchWheels | Controller (the Deck's controls or an Xbox pad) | Keyboard + mouse: Bartender4, desk keybinds |
| Picture and sound | Deck | gamescope moves the picture to the TV and SteamOS moves the sound to the dock's HDMI | Same |

**At launch,** `couch wow-prep` looks at the hardware:

- Docked to a TV or monitor: TV graphics. Otherwise: Deck-screen graphics.
- A real keyboard **and** mouse on the dock, and no Xbox pad: the keyboard + mouse UI.
- Anything else: the controller UI. The Deck's own controls always count as a controller.

**While you play,** CouchUI follows you:

- **Dock or undock:** render scale, FPS cap and vsync switch on the spot (after the fight if
  you're in combat).
- **Type on a real keyboard** in the controller UI: it offers keyboard + mouse mode. Typing
  into chat or a text box doesn't count, so Steam's on-screen keyboard never triggers it.
- **Press a button or move a stick** in keyboard mode: it offers controller mode.
- A switch takes one reload: **A** = yes, **B** = no. Each direction is offered once per
  session, and **No** keeps your mode until the next launch.

The trackpads move the mouse cursor but never count as keyboard + mouse. Under Steam Input,
WoW always sees a controller on the Deck, so the small **CouchDeck** addon tells CouchUI to
follow the input you actually use instead. Any time, `/couch mode controller|desk|auto` or
Ctrl-Shift-M switches by hand.

## Controls

The **"WoW Couch (Deck)"** template:

| Deck control | WoW gets | Use in WoW Forever |
| --- | --- | --- |
| Sticks, ABXY, D-pad, LB/RB, LT/RT, View/Menu | The same Xbox buttons | Forever's gamepad UI and Easy Controller, the same as on the PC |
| **L4** | LT | First bar layer, without taking your finger off LB |
| **R4** | RT | Second bar layer |
| **L5** | LT + RT | Third layer (L5 + D-pad left = Social wheel) |
| **R5** | Right mouse click | Loot, talk, or use what the cursor points at |
| Right trackpad | Mouse cursor, click = left click | Menus the gamepad UI can't reach, bags, tooltips |
| Left trackpad | Mouse wheel, click = right click | Camera zoom, scrolling lists |
| Gyro | Off | Turn it on under *Gyro Behavior* to aim the ground-target ring by tilting |

An Xbox pad has no back buttons, so the back buttons send chords and mouse clicks. Steam's
shortcuts still work: **Steam + R1** takes a screenshot, **Steam + X** opens the keyboard, and
**...** opens the quick menu (TDP, FPS limit, brightness). `/couch help` shows the in-game
map.

A Steam client update may replace the template folder. If the template is gone, run
`./install.sh --steam-deck` again. If Steam doesn't list it, start from **Gamepad with Mouse
Trackpad** and set the rows above by hand.

**An Xbox controller** pairs in *Settings > Bluetooth*, or plug it in. Steam hands it to WoW as
an Xbox pad, and the Deck's controls keep working alongside it. **A keyboard and mouse** go on
the dock or pair over Bluetooth.

In game: *Options > Gameplay > Gamepad* has **Enable Gamepad UI** (on in controller mode).
Lowering *Back Pedal* and *Stick Run* to about 0.3 smooths movement. If the UI is big on the 7"
screen, try `/couch scale 0.9` and `/couch font 16`.

## Performance and battery

SteamDeckHQ tested WoW Forever on 2026-11-10. At 1280x800 with 66% render + FSR, quality 5 and
vsync off, it ran 75–105 FPS in the open world and about 60 in dungeons and cities, drawing
about 25 W uncapped. The `handheld` profile caps it at 45 FPS to save battery. Leave Steam's
per-game TDP limit off for it.

| Profile | File | Settings |
| --- | --- | --- |
| Handheld | `~/.config/gameprofile/wow-handheld.cvars` | `renderScale 0.667`, `maxFPS 45`, `graphicsQuality 5`, `vsync 0` |
| Battery saver | Edit the same file | `renderScale 0.33`, `graphicsQuality 1`, `maxFPS 30`, plus 6–7 W TDP in the quick menu. About 30 FPS and much longer play |
| Docked | `~/.config/gameprofile/wow-couch.cvars` | `renderScale auto` (~1600 px wide, any TV), `maxFPS auto` (60), `vsync 1` |

## Troubleshooting

| Problem | Check |
| --- | --- |
| Wrong graphics or UI at launch | `couch` shows what it sees. A docked screen has to show as `connected`, and the keyboard and mouse have to be real USB or Bluetooth devices. `couch on` / `couch off` force docked / handheld; `couch input controller\|desk\|auto` forces the UI. |
| Nothing changes at all | `~/.cache/couch/deck-wow.log`: is the launch option set? `systemctl --user status couchmode-deck` |
| Blurry on the TV | Properties > Game Resolution = Native |
| Keyboard mode offered when you didn't want it | Answer **B**: no more offers this session. `/couch deck off` stops only the graphics switch. |
| Battle.net login freezes | Put `WINE_SIMULATE_WRITECOPY=1` in front of the launch option |
| Battle.net Agent errors | Delete `drive_c/ProgramData/Battle.net/Agent` in the prefix and log in again |
| Template not in Steam | Restart Steam; run `./install.sh --steam-deck` again; or set the controls by hand |

## Command reference

| Command | What it does |
| --- | --- |
| `couch` | Deck model, dock, keyboard / mouse / pad, WoW folder, next launch's graphics |
| `couch on \| off \| auto` | Force docked or handheld graphics, or follow the dock again |
| `couch input controller \| desk \| auto` | Force the WoW UI, or follow the hardware again |
| `couch wow-prep` | What the launch option runs: graphics, UI and addons now |
| `couch platform auto \| steamdeck \| pc`, `couch --steam-deck ...` | Deck mode by hardware (Jupiter / Galileo), forced, or for one command |
| `deck-wow %command%` | The Steam launch option |
| `/couch deck on \| off` | In game: the live graphics switch on dock and undock |
| `/couch mode controller \| desk \| auto`, `/couch help` | In game: switch the UI; the controller map |

## Where things are kept

| What | Where |
| --- | --- |
| Profiles, switches, the remembered WoW folder | `~/.config/gameprofile/` (`wow-handheld.cvars`, `wow-couch.cvars`, `override`, `input`, `platform`, `wow-dir`) |
| Launch log | `~/.cache/couch/deck-wow.log` |
| Service | `~/.config/systemd/user/couchmode-deck.service` |
| Controller template | `~/.local/share/Steam/controller_base/templates/controller_neptune_wow_couch.vdf` |
| WoW | `compatdata/<id>/pfx/drive_c/Program Files (x86)/World of Warcraft/_forever_` |

All of it is under `/home/deck`, which SteamOS updates keep.

## What doesn't come along from the PC

These need GNOME and PipeWire services that SteamOS Game Mode doesn't run:

- `pad`: Steam already drives the desktop with the Deck's controls.
- `audio`, EasyEffects and the headset jack: SteamOS routes the sound.
- Spotify smart music.
- Discord voice from the controller.
- The Govee lights.

MIT licensed. Not affiliated with Blizzard, Valve or the addon authors. See the
[main README](../README.md) for the other setups.
