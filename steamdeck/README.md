# wow-couch for Steam Deck: WoW Forever in the hand and on the TV

This README is for playing **World of Warcraft: Forever** on a **Steam Deck** (SteamOS). It
works in the hand, and on a dock with a TV using the Deck's controls, an Xbox controller, or
keyboard + mouse. Using a Linux PC with a TV instead? See [../README-linux.md](../README-linux.md).
A Mac with GeForce NOW? See [../gfn/README.md](../gfn/README.md).

Like on the laptop, everything switches by itself:

| | in the hand | docked, playing with a controller | docked, playing with keyboard + mouse |
|---|---|---|---|
| graphics | `handheld`: 1280x800, 66% render + FSR, quality 5, vsync off, 45 FPS cap | `couch`: ~1600 px wide render FSR-upscaled to the TV, vsync, 60 FPS | same as with a controller |
| WoW UI and controls | controller: Forever's gamepad UI + Easy Controller + CouchWheels | controller (Deck's controls or a paired Xbox pad) | keyboard + mouse: Bartender4 + desk keybinds |
| picture / sound | Deck | gamescope puts the picture on the TV and SteamOS moves the sound to the dock's HDMI. wow-couch doesn't touch either. | same |

**When it switches:**

- **At launch:** `couch` looks at the hardware.
  - Docked to a TV or monitor: TV graphics. Otherwise: Deck-screen graphics.
  - A real keyboard **and** mouse on the dock (USB or Bluetooth) and no Xbox pad: keyboard +
    mouse UI.
  - Anything else: controller UI. The Deck's own controls always count as a controller.
- **During the game:**
  - Dock or undock, and CouchUI switches render scale, FPS cap and vsync on the spot (after
    the fight if you're in combat).
  - Type on a real keyboard in the controller UI and CouchUI offers keyboard + mouse mode.
    Typing into chat or a text box doesn't count, so Steam's on-screen keyboard never triggers
    it.
  - Press a button or move a stick on the Deck or an Xbox pad in keyboard mode and CouchUI
    offers controller mode.
  - Switching needs one reload (**A** = yes, **B** = no). Each direction is offered once per
    session. **No** keeps the current mode until the next launch.
- **Any time:** `/couch mode controller|desk|auto`, or Ctrl-Shift-M at the keyboard.

The trackpads move the mouse cursor but never count as "keyboard + mouse". The Deck reaches
WoW through Steam Input as an Xbox pad, so in game it always looks as if a controller is
connected. The small **CouchDeck** addon tells CouchUI it is running on a Deck, so it follows
what you actually use instead.

## What you need

- Steam Deck LCD or OLED on SteamOS 3.x, a Battle.net account and WoW subscription or Game Time
- For the TV: a dock or USB-C hub with HDMI/DP
- Optional: an Xbox controller (Bluetooth or USB), a keyboard + mouse (USB or Bluetooth)

## 1. Battle.net + WoW (Desktop Mode, once)

1. Hold the power button > **Switch to Desktop**. Download `Battle.net-Setup.exe` in the
   browser.
2. In Steam: **Games > Add a Non-Steam Game to My Library > Browse**. Set the file type to
   *All files*, pick the setup file and add it.
3. Open the shortcut's **Properties > Compatibility** and force **Proton Experimental**, or
   **GE-Proton** via ProtonUp-Qt from Discover. Proton 9 gets *"Battle.net Agent went to sleep"*.
4. Start the shortcut, install Battle.net, log in, and install **WoW Forever**.
5. Edit the same shortcut (don't add a new one):
   - **Target:** `"/home/deck/.local/share/Steam/steamapps/compatdata/<id>/pfx/drive_c/Program Files (x86)/Battle.net/Battle.net Launcher.exe"`
   - **Start In:** that folder
   - Put both in quotes. `<id>` is the newest folder in `compatdata`.
   Rename the shortcut to *World of Warcraft* if you like.
6. Battle.net settings: *When I launch a game* = **Exit Battle.net completely**.

## 2. Addons

Install them in Desktop Mode, using CurseForge/Wago in the browser or a manager, into
`.../_forever_/Interface/AddOns`:

- **Easy Controller**: needed for the controller UI
- **Bartender4**: needed for the keyboard + mouse UI
- Optional: Questie (+ QuestieDB), Auctionator, Pawn, TomTom, GTFO. `couch` turns these on
  for every character.

Do **not** use ConsolePort. It breaks Forever's own gamepad UI ("execution tainted by
'ConsolePort'"), and `couch` switches it off at every launch.

## 3. Install wow-couch (Desktop Mode, Konsole)

```sh
git clone https://github.com/GrayManSam/wow-couch && cd wow-couch
./install.sh --steam-deck
```

This needs no sudo and no `steamos-readonly`. Everything goes into `/home/deck`, so it survives
SteamOS updates. It installs:

- `couch` and the `couchmode-deck` service (docked or handheld, keyboard or controller)
- `deck-wow` (Steam launch option)
- the WoW profiles (`~/.config/gameprofile/wow-handheld.cvars` and `wow-couch.cvars`)
- CouchUI, CouchWheels and CouchDeck, copied into the WoW folder it finds in the Steam prefix
- the Steam Input template

If several prefixes have WoW in them, choose one with
`WOW_DIR=/path/to/_forever_ ./install.sh --steam-deck`. To update later, run `git pull` and
then `./install.sh --steam-deck`.

Check it with `couch`. It shows the Deck model, what it is docked to, the keyboard, mouse and
Xbox pad it sees, the WoW folder and the next launch's graphics.

## 4. Steam shortcut settings

**Properties > Launch Options:**

```
~/.local/bin/deck-wow %command% --exec="launch WoWF"
```

`deck-wow` runs `couch wow-prep`, which sets graphics, UI and addons for how the Deck is set
up right now. Then it starts Battle.net, which goes straight into WoW Forever. Leave out
`--exec=...` to get the Battle.net window instead. If the login freezes, put
`WINE_SIMULATE_WRITECOPY=1` in front: `WINE_SIMULATE_WRITECOPY=1 ~/.local/bin/deck-wow %command% ...`.
The log is in `~/.cache/couch/deck-wow.log`.

For docked play, set **Properties > Game Resolution = Native** so WoW renders for the TV.
With the default setting, gamescope keeps WoW at 1280x800 and stretches it.

## 5. Controller layout (Steam Input)

Restart Steam once after installing. Then, in Game Mode, open the shortcut and go to
**controller icon > Edit Layout > Browse Layouts > Templates > "WoW Couch (Deck)"**. A Steam
client update may replace its template folder. If the template is gone, run
`./install.sh --steam-deck` again. If Steam doesn't list it, start from **Gamepad with Mouse
Trackpad** and set the rows below by hand.

| Deck control | WoW gets | use in WoW Forever |
|---|---|---|
| sticks, ABXY, D-pad, LB/RB, LT/RT, View/Menu | the same Xbox buttons | Forever's gamepad UI + Easy Controller, same as on the PC |
| **L4** | LT | first bar layer, without taking your index finger off LB |
| **R4** | RT | second bar layer |
| **L5** | LT + RT | third layer (e.g. L5 + D-pad left = Social wheel) |
| **R5** | right mouse click | loot / talk / use what the cursor points at |
| right trackpad | mouse cursor, click = left click | menus the gamepad UI can't reach, bags, tooltips |
| left trackpad | mouse wheel, click = right click | camera zoom, scroll lists |
| gyro | off | turn on under *Gyro Behavior* to aim the ground-target ring by tilting |

The back buttons can't reach WoW as buttons of their own, because an Xbox pad has none, so
they send chords and mouse clicks. Steam's quick buttons still work: **Steam + R1** takes a
screenshot, **Steam + X** opens the keyboard, and **...** opens the quick menu (TDP, FPS
limit, brightness).

**Xbox controller:** pair it in *Settings > Bluetooth* or plug it in. Steam hands it to WoW as
an Xbox pad with the same buttons, and the Deck's own controls keep working alongside it.
**Keyboard + mouse:** plug them into the dock or pair them over Bluetooth. They decide the UI
at the next launch, and while you play when you type.

## 6. Performance and battery

These numbers come from SteamDeckHQ's WoW Forever test (2026-11-10). In the hand, 66% render +
FSR, quality 5 and vsync off gives 75-105 FPS in the open world and about 60 in dungeons and
cities, at about 25 W uncapped. The `handheld` profile caps it at 45 FPS to save battery.
Leave Steam's per-game TDP limit off for this profile.

**Battery saver:** in `~/.config/gameprofile/wow-handheld.cvars` set `renderScale 0.33`,
`graphicsQuality 1` and `maxFPS 30`, and set a 6-7 W TDP in the quick menu. That gives about
30 FPS and much longer play. Docked graphics are in `wow-couch.cvars`; `renderScale auto`
renders ~1600 px wide whatever the TV's resolution.

## 7. Recommended in game

- *Options > Gameplay > Gamepad*: **Enable Gamepad UI**. `couch` turns it on in controller
  mode. Lower *Back Pedal* and *Stick Run* thresholds to about 0.3 for smoother movement.
- If the UI feels big on the 7" screen: `/couch scale 0.9` and `/couch font 16`.
- `/couch help` shows the controller map: every button, wheel and macro.

## 8. Troubleshooting

| Problem | Check |
|---|---|
| Wrong graphics / UI at launch | `couch` shows what it sees. Docked needs the screen to show as `connected`; keyboard + mouse must be real USB/Bluetooth devices. `couch on` / `couch off` force docked / handheld; `couch input controller\|desk\|auto` forces the UI. |
| Nothing changes at all | `~/.cache/couch/deck-wow.log`: is the launch option set? `systemctl --user status couchmode-deck`. |
| Blurry on the TV | Properties > Game Resolution = Native (section 4). |
| Keyboard mode offered when I didn't want it | Answer **B** (no): no more offers this session. `/couch deck off` stops only the graphics switch. |
| Battle.net login freezes / Agent errors | `WINE_SIMULATE_WRITECOPY=1` (section 4); delete `drive_c/ProgramData/Battle.net/Agent` in the prefix. |
| Template not in Steam | Restart Steam; run `./install.sh --steam-deck` again; or set the table in section 5 by hand. |

## Commands

```
couch                      Deck model, docked or handheld, keyboard / mouse / pad, WoW folder, next launch
couch on | off | auto      force docked / handheld graphics, or follow the dock again
couch input controller|desk|auto
                           force the WoW UI, or follow the hardware again
couch platform steamdeck   Deck mode on another PC (auto = by hardware: Jupiter / Galileo)
couch --steam-deck ...     one command in Deck mode
/couch deck on|off         in game: live graphics switch on (un)dock
/couch mode controller|desk|auto
                           in game: switch the UI now (auto = follow what you use)
```

## What doesn't come along from the PC setup

These need GNOME/PipeWire services that SteamOS Game Mode doesn't run:

- `pad` (Steam already drives the desktop with the Deck's controls)
- `audio`, EasyEffects and the controller headset jack (SteamOS routes the sound)
- Spotify smart music
- Discord voice from the controller
- the Govee lights
