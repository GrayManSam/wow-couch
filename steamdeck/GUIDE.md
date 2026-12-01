# WoW Forever on a Steam Deck (SteamOS)

In the hand it plays on the Deck's screen with its own controls. On a dock with a TV it
switches to TV graphics by itself, like the laptop does when it is plugged into the TV.
Controls are the Deck's own or a paired Xbox controller. Both go through Steam Input, and WoW
sees an Xbox pad either way.

| | handheld | docked to a TV / monitor |
|---|---|---|
| WoW profile | `handheld` (`~/.config/gameprofile/wow-handheld.cvars`) | `couch` (`wow-couch.cvars`) |
| graphics | 1280x800, 66% render + FSR, quality 5, vsync off, 45 FPS cap | ~1600 px wide render, FSR-upscaled to the TV, vsync, 60 FPS |
| picture / sound | Deck | gamescope moves the picture and SteamOS moves the sound to the dock's HDMI. wow-couch doesn't touch either. |
| controls | WoW Forever's gamepad UI + Easy Controller + CouchWheels | same |

The profile is picked when the game starts. If you dock or undock **while WoW is running**,
CouchUI switches render scale, FPS cap and vsync on the spot (after the fight ends if you are
in combat). `/couch deck off` turns that off.

Numbers: SteamDeckHQ's WoW Forever test (2026-11-10). 1280x800 with 66% render + FSR, quality 5
and vsync off gives 75-105 FPS in the open world and about 60 in dungeons and cities, at about
25 W uncapped. Battery saver: `renderScale 0.33`, `graphicsQuality 1`, `maxFPS 30`, plus a
6-7 W TDP in the Steam quick menu, gives about 30 FPS. Leave Steam's per-game TDP limit off
for the normal profile.

## 1. Battle.net + WoW (Desktop Mode, once)

1. Download `Battle.net-Setup.exe`. In Steam: **Games > Add a Non-Steam Game > Browse**, set
   file type to *All files*, then pick it.
2. Open the shortcut's **Properties > Compatibility**. Force **Proton Experimental** or
   **GE-Proton** (via ProtonUp-Qt). Proton 9 gets *"Battle.net Agent went to sleep"*.
3. Run it, install Battle.net, log in, and install **WoW Forever**.
4. Edit the same shortcut (don't add a new one). Set **Target** to
   `"/home/deck/.local/share/Steam/steamapps/compatdata/<id>/pfx/drive_c/Program Files (x86)/Battle.net/Battle.net Launcher.exe"`
   and **Start In** to that folder, both in quotes.
5. Battle.net settings: *When I launch a game* = **Exit Battle.net completely**.
6. If the login freezes, add `WINE_SIMULATE_WRITECOPY=1` before `%command%` (step 3).
   For Agent errors, delete `drive_c/ProgramData/Battle.net/Agent` in the prefix.

## 2. Addons (in WoW, or with CurseForge/Wago in Desktop Mode)

Into `.../_forever_/Interface/AddOns`: **Easy Controller** (required), plus Questie,
Auctionator, Pawn, TomTom and GTFO if you like. Do **not** use ConsolePort: it taints
Forever's own gamepad UI, and `couch` switches it off every launch.

## 3. wow-couch (Desktop Mode, Konsole)

```sh
git clone https://github.com/GrayManSam/wow-couch && cd wow-couch
./install.sh --steam-deck
```

This needs no sudo and no `steamos-readonly`. Everything lands in `/home/deck`, so it survives
SteamOS updates. It installs:

- `couch` and the `couchmode-deck` service (docked/handheld)
- `deck-wow` (the Steam launch option)
- the profiles
- CouchUI and CouchWheels, copied into the WoW folder it finds in the Steam prefix
- the Steam Input template

Check it with `couch`. It shows the Deck model, what it is docked to, the WoW folder and the
next launch's graphics. If several prefixes have WoW in them, set the folder with
`WOW_DIR=/path/to/_forever_ ./install.sh --steam-deck`.

## 4. Steam shortcut settings

**Properties > Launch Options:**

```
~/.local/bin/deck-wow %command% --exec="launch WoWF"
```

`deck-wow` runs `couch wow-prep` (graphics + addons for handheld/docked), then starts
Battle.net, which goes straight into WoW Forever. Without `--exec=...` you get the Battle.net
window. The log is in `~/.cache/couch/deck-wow.log`.

Docked, **Properties > Game Resolution = Native** lets WoW render for the TV. With the
default, gamescope keeps WoW at 1280x800 and stretches it.

## 5. Controller layout (Steam Input)

Restart Steam once after the install. Then in Game Mode, open the shortcut's **controller icon
> Edit Layout > Browse Layouts > Templates > "WoW Couch (Deck)"**. A Steam client
update may replace its template folder; if the template is gone, run `./install.sh --steam-deck`
again. If Steam doesn't list it, start from the **Gamepad with Mouse Trackpad** template and
set the rows below by hand.

| Deck control | WoW gets | use in WoW Forever |
|---|---|---|
| sticks, ABXY, D-pad, LB/RB, LT/RT, View/Menu | the same Xbox buttons | Forever's gamepad UI + Easy Controller, unchanged from the TV setup |
| **L4** | LT | first bar layer without taking your index finger off LB |
| **R4** | RT | second bar layer |
| **L5** | LT + RT | third layer (e.g. hold L5 + D-pad left = Social wheel) |
| **R5** | right mouse click | loot / talk / use what the cursor points at |
| right trackpad | mouse cursor, click = left click | menus the gamepad UI can't reach, bags, tooltips |
| left trackpad | mouse wheel, click = right click | camera zoom, scroll lists |
| gyro | off | turn on under *Gyro Behavior* if you like aiming the ground-target ring with it |

The back buttons can't reach WoW as buttons of their own (Steam Input emulates an Xbox pad,
which has none), so they send chords and mouse clicks. In-game help: `/couch help`.

**Xbox controller on the Deck:** pair it under *Settings > Bluetooth* or plug it in. Steam
passes it to WoW as an Xbox pad with the same buttons. The Deck's own controls keep working
too. In handheld mode both work at once.

## 6. Recommended in game

- *Options > Gameplay > Gamepad*: **Enable Gamepad UI** (`couch` turns this on every launch).
  Lower *Back Pedal* and *Stick Run* thresholds to about 0.3 for smoother movement.
- `/couch scale 0.9` and `/couch font 16` if the UI feels big on the 7" screen. CouchUI keeps
  font/scale per profile (Couch) for both handheld and docked.

## Commands

```
couch                      Deck model, docked or handheld, WoW folder, next launch's graphics
couch on | off | auto      force docked / handheld graphics, or follow the dock again
couch platform steamdeck   Deck mode on another PC (auto = by hardware: Jupiter / Galileo)
couch --steam-deck ...     one command in Deck mode
/couch deck on|off         in game: live switch when (un)docking
```

What doesn't come along from the laptop setup: `pad` (Steam already drives the desktop with
the Deck's controls), `audio`/EasyEffects and the headset jack (SteamOS routes the sound),
Spotify smart music, Discord voice from the controller, and the Govee lights. Those depend on
GNOME/PipeWire services that SteamOS Game Mode doesn't run.
