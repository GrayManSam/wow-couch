<p align="center">
  <img src="docs/assets/banner.png" alt="wow-couch: pixel art of a TV, a couch with a controller, a docked Steam Deck and a MacBook" width="760">
</p>

# wow-couch for Linux PCs

**Plug the laptop into the TV and WoW Forever, the desktop and the sound switch to the couch.**

This is the original wow-couch setup and the most complete one. With the TV plugged in, the
TV becomes the screen, the sound and a dialog-friendly EQ move to it, the Xbox controller
drives the desktop, and WoW starts with TV graphics and the controller UI. Unplug it and your
desk layout, sound and keyboard UI come back.

It's built on Fedora + GNOME with WoW running through Battle.net under GE-Proton
(umu-launcher) and an Xbox controller over Bluetooth, USB or the Wireless Adapter.

> Played daily on Fedora 43 + GNOME 49 on a Framework laptop. Using a Steam Deck or a Mac
> instead? See [steamdeck/README.md](steamdeck/README.md) or [gfn/README.md](gfn/README.md).

## Contents

- [Install](#install)
- [Couch mode and desk mode](#couch-mode-and-desk-mode)
- [The TV](#the-tv)
- [The controller on the desktop](#the-controller-on-the-desktop)
- [WoW: launch, graphics and addons](#wow-launch-graphics-and-addons)
- [CouchUI in game](#couchui-in-game)
- [Sound and the headset](#sound-and-the-headset)
- [Music](#music)
- [Discord voice](#discord-voice)
- [Guild invites](#guild-invites)
- [Troubleshooting](#troubleshooting)
- [Command reference](#command-reference)
- [Where things are kept](#where-things-are-kept)

## Install

You need:

- GNOME 49 (Mutter's `gdctl`), PipeWire (`pactl`) and Python 3.11 or newer.
- WoW Forever via Battle.net under GE-Proton + umu-launcher. The default game folder is
  `~/Games/battlenet/drive_c/Program Files (x86)/World of Warcraft/_forever_`; set `WOW_DIR`
  if yours differs. The Proton paths are variables at the top of `bin/battlenet`.
- Access to `/dev/uinput` and the controller's event device for `pad` (the `input` group or a
  udev rule).

```sh
git clone https://github.com/GrayManSam/wow-couch && cd wow-couch
WOW_DIR="/path/to/_forever_" ./install.sh       # WOW_DIR only if not the default
battlenet --install                    # Battle.net into ~/Games/battlenet, then install WoW
sudo ~/.local/bin/xbox-bt-tune         # optional, once: controller udev rule + low latency
couch                                  # what it sees and what it will do
```

Log out and back in once so GNOME loads the on-screen keyboard bridge. Then in WoW install
**Easy Controller** (controller UI) and **Bartender4** (keyboard UI) from CurseForge or Wago.
These are suggested and all have Forever builds: Auctionator (Wago), Pawn, TomTom, GTFO
(WoWInterface) and Questie (GitHub releases).

`install.sh` puts the scripts in `~/.local/bin` and the profiles in `~/.config/gameprofile`
(your own tuning is kept). It copies CouchUI, CouchWheels and CouchDeck into WoW, adds the
EasyEffects presets, and enables the `padmode`, `couchmode` and `xbox-headset` services.

**Optional pieces:**

| For | Run once |
| --- | --- |
| Movable on-screen keyboard | Install the GNOME extension [GJS OSK](https://extensions.gnome.org/extension/5949/gjs-osk/) |
| Headset in the controller's jack (USB-C / Wireless Adapter) | `sudo ./headset/install-xone.sh` |
| Spotify with WoW | `wow-music playlist <link>` (see [Music](#music)) |
| Discord voice from the controller | `discord-voice setup` (see [Discord voice](#discord-voice)) |
| Voice overlay in game | `flatpak install --user flathub io.github.trigg.discover_overlay` |

## Couch mode and desk mode

The `couchmode` service watches for the TV. A screen counts as a TV if its EDID says it's at
least 100 cm wide or its name contains "TV".

| | Couch mode (TV plugged in) | Desk mode |
| --- | --- | --- |
| Screens | TV only while the lid is closed, WoW runs, or after `couch on`; laptop + TV with the lid open | your desk layout back |
| Sound | TV, with the `Couch-TV` EQ (`Couch-TV-Night` 23:00–07:00) | your desk output and preset |
| Desktop | the controller drives it (`pad` on) | keyboard + mouse |
| WoW graphics | `wow-couch.cvars`: render ~1080p of the TV, FPS = the TV's refresh | `wow-desk.cvars` |

**WoW's UI follows the controller, not the screen.** With an Xbox controller connected you get
the controller UI (Easy Controller, wheels, the gamepad interface). Without one you get the
keyboard + mouse UI (Bartender4, desk keybinds), at the desk or on the TV. In game, CouchUI
switches when the controller connects or goes, after one reload.

`couch on` and `couch off` force a mode and `couch auto` follows the TV again. `couch input
controller|desk|auto` does the same for the UI.

## The TV

Every TV is set up from its EDID when it's plugged in:

- its native resolution
- the highest refresh the HDMI link really carries. The 3rd-gen Framework HDMI card is 600 MHz:
  4K60, 1440p120 and 1080p120. 4K120 is skipped because it goes black.
- a desktop scale for a ~1920-wide couch desktop
- HDR when the TV and GNOME support it, and full RGB when the TV honors it
- GNOME's *Adjust for TV* underscan for TVs that crop the edges

`couch` shows what the TV can do, the plan, and hints for settings on the TV itself (enhanced
HDMI mode, PC input name, Just Scan). Layouts go through Mutter's D-Bus API, so there's no
*Keep changes?* dialog, and `--dry-run` only checks them.

| Option | Effect |
| --- | --- |
| `couch underscan on \| off \| auto` | Shrink the picture for a TV that crops its edges (remembered per TV) |
| `couch sound auto \| day \| night \| off` | The couch EQ: night after 23:00, always day or night, or none |
| `~/.config/gameprofile/tv-<key>` | Override for every TV: `resolution`, `max-hz`, `scale`, `hdr`, `rgb-range`, `link-mhz`, `underscan` |
| `~/.config/gameprofile/tvs/<tv id>/<key>` | The same for one TV (`couch` shows its id) |
| `LAPTOP_MODE` at the top of `couch` | Your laptop panel's mode |

The screen layout never changes while Battle.net or WoW runs: Wine crashes on a monitor
reconfigure. The launcher switches to TV-only *before* Wine starts and back only *after* it's
gone.

## The controller on the desktop

`pad` lets the Xbox controller drive GNOME: the left stick moves the pointer, the right stick
scrolls, A clicks, X right-clicks, B is Esc, LB/RB switch windows and LT/RT switch tabs. It turns on with couch mode, and holding the **Xbox button for
1 s** toggles it any time. It pauses while a game runs so the game gets the controller, and
comes back when the game closes. `pad keys` prints the whole map.

**On-screen keyboard.** With [GJS OSK](https://extensions.gnome.org/extension/5949/gjs-osk/)
installed, **Y** opens and closes it, and it opens by itself when you click a text field.
**View + right-stick click** moves it to the next spot (bottom, top, the corners, middle).
Without the extension, `pad` uses GNOME's own keyboard through the small `pad-osk@local`
bridge.

**Share works everywhere, in game too:** hold to join or leave voice, double tap to mute, and
triple tap to deafen. Hold Share and push the right stick for music: left and right change the
track, up and down set the volume. In a game, a tap plays or pauses (on the desktop it takes a
screenshot). Hold **View** for system volume, tracks and the audio output.

Tune the pointer speed and dead zone at the top of `pad`. Games that pause it are listed in
`~/.config/padmode/games`.

## WoW: launch, graphics and addons

`battlenet --wow` starts a whole WoW session. Every step is timestamped in
`~/.cache/battlenet/launch.log`, and no step can block the launch:

1. **`couch wow-prep`** writes the profile's CVars into `Config.wtf` and switches addons in
   every character's `AddOns.txt`.
2. **`couch wow-display start`** puts the picture on the TV only.
3. **`audio wow start`** puts the sound on the TV with the `WoW` EQ, and Spotify starts if set
   up.
4. **Battle.net** launches WoW Forever directly and hides itself.
5. **When WoW exits**, the music stops, the sound and screens go back, and the Wine session
   ends.

A watchdog ends the invisible "closed to tray" Battle.net and a `Wow.exe` left hanging after
*Exit Game*. `battlenet --kill` stops everything; `--dry-run` only logs the sequence.

**Addons by UI.** `couch wow-prep` turns these on and off in each character's `AddOns.txt`:

| | Addons |
| --- | --- |
| Controller UI | Easy Controller, CouchWheels |
| Keyboard + mouse UI | Bartender4 |
| Always, when installed | CouchUI, CouchLights ([govee-wow](https://github.com/GrayManSam/govee-wow)), Auctionator, Pawn, Questie + QuestieDB, TomTom, GTFO |
| Never | ConsolePort (it taints Forever's gamepad UI: "execution tainted by 'ConsolePort'"), QuestieTrace |

**Graphics** come from `~/.config/gameprofile/wow-couch.cvars` and `wow-desk.cvars`, one
`name value` per line. In couch mode, `renderScale auto` renders about 1080p of the TV and FSR
upscales it, and `maxFPS auto` follows the TV's refresh. While Spotify plays, the game's own
music is off. CouchUI keeps combat logging on for the lights and smart music, so `wow-prep`
prunes old logs: the 3 newest stay while they total under 300 MB, and the newest always stays.

Open GTFO's settings with `/gtfo options`, not from the Options window: its panel there gets
the gamepad UI's actions blocked while it's open.

## CouchUI in game

CouchUI gives each UI its own Edit Mode layout ("Couch" or "Desk"), chat font and UI scale.
In the controller UI it adds:

- **Social wheel** (LT + RT + D-pad left): invite, inspect, the target's menu, trade, follow,
  add friend and leave group, all on your current target (pick it with LB). Your target is
  offered first for `/w` on Easy Controller's keyboard.
- **Hunter macros and wheel** (Fight, Panic potion, pet, stings, mark...) on your buttons, plus
  an **Emote** wheel.
- **Recruit** (LT + D-pad right): targets the nearest player of your faction with no guild. See
  [Guild invites](#guild-invites).
- **Quest item button**: the usable item of your current quest on one empty button.
- **Auto bag sort**: Clean Up Bags runs when you close your bags after a change, never in a
  fight or at a vendor, bank or mailbox.
- **`/couch help`**: the controller map, read live from Easy Controller: every button in every
  layer, the wheels, each macro, and the music and voice shortcuts.

At the desk it sets keyboard binds once: 1–6 and QERFTG, Shift and Ctrl bars, mouse 4/5 and
ZXCV, and Ctrl-Shift-M to switch UIs. `/couch binds undo` restores yours. `/couch arrange` moves
the minimap, chat, damage meter and quests out of the way. Anything WoW blocks is logged to
chat and `CouchUIDB.blocked`. `/couch` lists every command.

## Sound and the headset

**On the TV,** `couch` loads the `Couch-TV` EasyEffects preset for everything that plays:
movies, YouTube and games. It lifts dialog, cuts boom and mud, adds presence and a de-esser,
and evens out quiet voices against loud explosions and ads. `Couch-TV-Night` (23:00–07:00) is
tighter. WoW sessions use `WoW` / `WoW-Night`, and your desk preset comes back after. Spotify
is left out of every preset because it has its own EQ.

`audio wow doctor` prints the whole chain from WoW through EasyEffects to the TV and plays
three test beeps.

**Headset in the controller's jack.** It plays on the TV and the headset at once, like an Xbox,
and the headset mic becomes the default input. It switches by connection:

- **Bluetooth:** TV only. The jack carries no audio over Bluetooth.
- **USB-C or the Xbox Wireless Adapter:** TV + headset. This needs the `xone` driver.

`sudo ./headset/install-xone.sh` installs xone v0.5.8 with DKMS (signed with the enrolled key
under Secure Boot) plus the adapter firmware, and `--uninstall` removes it. xpad only loads when
xone isn't built for the running kernel, so a kernel update never leaves a USB controller
without a driver.

| Command | Effect |
| --- | --- |
| `audio headset status \| test` | What's connected and how it's routed; beeps + a mic level check |
| `audio headset chat-only on \| off` | Voice chat only in the headset, the game on both |
| `audio headset mirror tv \| never` | Game sound also on the TV when one is connected (default), or not |
| `audio headset mute [on\|off]` | The headset mic, with a sound cue |

Bluetooth audio devices that `audio` reconnects go in `~/.config/wow-audio/bt-devices`, one MAC
per line.

## Music

`battlenet --wow` plays your Spotify playlist, shuffled, while WoW runs, with the game's own
music off. When WoW exits, the music stops.

```sh
wow-music playlist https://open.spotify.com/playlist/...
```

That alone works with the Spotify desktop app, minimized. For the headless player
([Spotify Soloist](https://developer.spotify.com/documentation/soloist), Premium, about 55 MB
instead of about 1 GB):

1. Put the `soloist` binary in `~/.local/bin/`. Builds expire after 90 days; `wow-music
   update` fetches the current one, and does so by itself once a build is 60 days old.
2. Create your own API key at <https://developer.spotify.com/dashboard/soloist> and save it:
   `echo "SOLOIST_API_KEY=..." > ~/.config/wow-music/soloist.env && chmod 600 ~/.config/wow-music/soloist.env`
3. `wow-music pair` once, then pick **WoW Couch** in any Spotify app on the same network.

Open-source players (spotifyd, librespot) don't work anymore: Spotify refuses them audio keys.

**Smart mode** (headless player only): `wow-music scan` listens to each song's 30 s preview and
sorts the playlist into calm, steady and intense. While you play, it reads the combat log like
a game's own music engine:

- A song always plays to its end, and where you are picks the *next* one: calm exploring or in
  a city, steady in dungeons and raids, one step livelier while you fight a lot.
- Only a boss, PvP or a fight of 45 s+ out in the world cuts in with battle music. Afterwards
  the interrupted song continues where it stopped.
- No song comes back until most of its mood was heard, and the same artist never plays twice
  in a row.
- Silent intros are skipped and remembered, and silent endings are cut.

**Sound quality.** `wow-music` plays lossless FLAC (`wow-music quality
lossless|very_high|high`). Its own PipeWire EQ follows the output (`tv`, `laptop`, `airpods`,
`earbuds`, `headphones`, `speaker`) and switches within seconds when the output changes. On
the TV it skips the game's EasyEffects chain entirely. `pipewire/client-10-quality.conf`
raises the resampler quality for 44.1 → 48 kHz.

| Command | Effect |
| --- | --- |
| `wow-music toggle \| next \| prev`, `wow-music vol up \| down \| N` | Playback and Spotify's own volume |
| `wow-music mode smart \| random`, `wow-music moods all`, `wow-music tag calm \| steady \| intense` | How it picks; the sorting; re-sort the song that's playing |
| `wow-music eq`, `wow-music eq on \| off` | The curve in use; the TV EQ |
| `wow-music off` | No music with WoW |

Situations, zones, timings and EQ curves (`eq_profiles`, `eq_devices`) are in
`~/.config/wow-music/config.json`.

## Discord voice

```sh
echo 'My Server' > ~/.config/discord-voice/server
discord-voice setup        # once: your Discord application's client ID + secret, then Authorize
```

`discord-voice` joins, leaves, mutes and deafens through Discord's local RPC as **your own**
Discord application. There's no user token and no self-bot. Discord only grants the voice
scopes to the application's owner and team, so use an application you own: in the Developer
Portal under OAuth2, add the redirect `http://127.0.0.1`. The Share button drives it from the
controller. Discord's own overlay doesn't run on Linux; `discord-overlay` starts
[Discover Overlay](https://github.com/trigg/Discover) to show who's in voice and speaking.

## Guild invites

WoW Forever forbids guild invites from addons and macros ("macro script has been blocked"). Only
a typed `/ginvite` goes through, and `/ginvite` with no name invites your target. So the
**Recruit** button only picks the target, and the PC types the invite:

1. CouchUI flashes an event on the CouchLights strip.
2. govee-wow sees it in its screen capture.
3. It types Enter, `/ginvite`, Enter, Esc into the game with `xdotool`.

This needs govee-wow running with the strip. Each press asks one player, and nobody is asked
twice. `/couch recruit` shows the stats and `/couch recruit reset` starts over. Keep the chat
box closed when you press it. `pad` has an older trigger (LT + D-pad right, `touch
~/.config/padmode/recruit`), off by default because it misses presses.

## Troubleshooting

| Problem | Check |
| --- | --- |
| Nothing switches when the TV is plugged in | `couch` shows the screens it sees and whether the service runs; `journalctl --user -u couchmode -e`. `couch on` forces couch mode. |
| Picture cut off / black border | `couch underscan on` or `off`; the hints under `couch` name the TV's own setting. |
| TV black at 4K120 or no 4K offered | `couch` shows the HDMI link it plans for; cap it with `tv-max-hz`; turn on the TV's enhanced HDMI mode for that input. |
| No sound on the TV | `audio wow doctor` (the chain + 3 test beeps). |
| WoW doesn't start / Battle.net stays hidden | `~/.cache/battlenet/launch.log`; `battlenet --kill`, then again; `BATTLENET_DEBUG=1 battlenet --wow` writes a Proton log. |
| Controller not seen in WoW | `couch input` shows what WoW gets; run `sudo xbox-bt-tune` once (the hidraw rule). |
| "Execution tainted by 'ConsolePort'" | It's switched off every launch; remove it if you enabled it by hand. |
| Wrong UI after switching | In game: `/couch mode auto`, then `/couch layout`. |

## Command reference

| Command | What it does |
| --- | --- |
| `couch` | Profile, screens, controller, the TV's abilities and plan |
| `couch on \| off \| auto`, `couch input controller \| desk \| auto` | Force couch / desk, or the UI; or follow the hardware again |
| `couch display`, `couch wow-display start \| stop [--dry-run]` | Re-apply the screen rule; TV only while WoW runs |
| `couch underscan ...`, `couch sound ...` | Picture fit per TV; the couch EQ |
| `couch wow-prep` | Graphics, input and addons for the next launch |
| `battlenet`, `battlenet --wow`, `--kill`, `--install`, `--dry-run` | Battle.net; a WoW session; stop all; install; log only |
| `pad`, `pad on \| off`, `pad keys`, `pad status`, `pad test` | Controller desktop mode, its map and state, raw buttons |
| `audio wow start \| stop \| route \| doctor`, `audio headset ...` | Sound for WoW; headset routing |
| `wow-music ...` | Music (see [Music](#music)) |
| `discord-voice join \| leave \| toggle \| mute \| deafen \| status \| setup` | Voice from the couch |
| `/couch`, `/couch help`, `/couch mode`, `/couch binds [undo]`, `/couch arrange [undo]` | In game: status, controller map, UI, desk binds, layout |

## Where things are kept

| What | Where |
| --- | --- |
| Profiles, overrides, per-TV settings | `~/.config/gameprofile/` |
| Saved screen layouts | `~/.cache/couch/` |
| Launch log, Proton log | `~/.cache/battlenet/` |
| Music settings, Soloist key | `~/.config/wow-music/` |
| Discord app, server, token | `~/.config/discord-voice/` (token and config 0600) |
| Games that pause `pad`, Bluetooth audio devices | `~/.config/padmode/games`, `~/.config/wow-audio/bt-devices` |
| EasyEffects presets, PipeWire quality | `~/.config/easyeffects/output/`, `~/.config/pipewire/client.conf.d/` |
| Services | `~/.config/systemd/user/` |
| WoW | `_forever_/WTF/Config.wtf`, `WTF/Account/*/*/*/AddOns.txt`, CouchUI's `CouchUIDB` |

MIT licensed. Not affiliated with Blizzard, Microsoft, Spotify, Discord or the addon authors.
See the [main README](README.md) for the other setups.
