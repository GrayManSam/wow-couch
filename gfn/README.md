# wow-couch for Mac + GeForce NOW: WoW Forever with a controller

This README is for playing **World of Warcraft: Forever** on a **MacBook through GeForce NOW**
with a Bluetooth controller (written for a PowerA Switch controller with back buttons; Xbox and
PlayStation controllers work too). Using a Linux PC with a TV instead? See
[README-linux.md](https://github.com/GrayManSam/wow-couch/blob/main/README-linux.md). A Steam
Deck? See [steamdeck/README.md](https://github.com/GrayManSam/wow-couch/tree/main/steamdeck).

WoW runs on NVIDIA's computer in the cloud. The Mac only shows the picture and sends the
controller's buttons, so the Mac needs no WoW install and no addons.

**You need:**

- a GeForce NOW **Performance or Ultimate** membership. Addons only work on a paid
  membership, and the free tier also stops after 1 hour.
- a WoW subscription or Game Time
- macOS 11.1 or newer
- 5 GHz Wi-Fi (see section 2)

## What's in the package

Someone with the repo builds it with `./install.sh --geforce-now`, which writes
`dist/wow-couch-gfn.zip`. Copy the zip to the Mac by AirDrop, USB stick or a cloud drive.
Nothing in it needs admin rights or Python.

| File | What it does |
|---|---|
| `Setup.command` | One-time setup: installs `wow-gfn` into `~/Applications/wow-couch-gfn` and makes the **WoW Couch** app |
| `wow-gfn` | The helper. `wow-gfn` starts GeForce NOW and keeps the Mac awake while it streams. `setup`, `doctor` (controller, Wi-Fi band, power, app check), `test` (controller test). |
| `pad-test.html` | Controller test in the browser: every button, the back buttons, Switch vs Xbox layout |
| `README.md` | This file |
| `addons.md` | Which addons to tick in GeForce NOW's Addons menu |

## Every day

1. Wake the controller (press any button).
2. Click **WoW Couch** in the Dock. GeForce NOW opens, and the Mac stays awake until you quit it.
3. Start WoW Forever in GeForce NOW and play.

If something is off, run `~/Applications/wow-couch-gfn/wow-gfn doctor` in Terminal.

Contents:

1. [Install (once)](#1-install-once)
2. [Pair the controller (once)](#2-pair-the-controller-once)
3. [Test the controller](#3-test-the-controller)
4. [Back buttons](#4-back-buttons)
5. [GeForce NOW settings](#5-geforce-now-settings)
6. [First time in WoW](#6-first-time-in-wow)
7. [What carries over and what doesn't](#7-what-carries-over-and-what-doesnt)
8. [If the controller doesn't work](#8-if-the-controller-doesnt-work)
9. [Button names](#9-button-names)

## 1. Install (once)

1. Install the GeForce NOW app: <https://www.nvidia.com/en-us/geforce-now/download/>.
   Sign in, then link your Battle.net account when it asks.
2. Unzip `wow-couch-gfn.zip`. **Right-click** `Setup.command` and choose **Open**. The
   right-click is only needed the first time, because the file came from another computer.
   If macOS still blocks it, open Terminal and type `bash `, drag `Setup.command` into the
   window, and press Enter.
3. Setup asks two things:
   - **App or Chrome:** pick the app first.
   - **WoW's game-id:** optional. You can skip it.
4. Setup makes **WoW Couch** in your Applications folder. Drag it to the Dock. Clicking it
   opens GeForce NOW and keeps the Mac awake until you quit. A controller doesn't count as
   using the Mac, so without it the screen would dim in the middle of a fight.

Check that everything is ready at any time by typing
`~/Applications/wow-couch-gfn/wow-gfn doctor` in Terminal.

## 2. Pair the controller (once)

The back buttons are on the **PowerA Enhanced** Wireless Controller. The plain PowerA
Wireless Controller has none.

1. Put in fresh batteries.
2. On the Mac, open **System Settings > Bluetooth**.
3. Hold **SYNC** on the controller for 3 seconds until the lights run back and forth.
4. Click **Connect** next to the controller when it appears. It usually shows up as
   **Pro Controller**.
5. Next time, press any button to wake it and it reconnects by itself. Pressing SYNC while
   it is connected turns it off.

**Wi-Fi:** use your router's **5 GHz** network. Bluetooth and 2.4 GHz Wi-Fi share the same
radio band on a MacBook Air, which causes lag and controller dropouts. `wow-gfn doctor`
tells you which band you are on.

## 3. Test the controller

Run `~/Applications/wow-couch-gfn/wow-gfn test`, or open `pad-test.html`. Press buttons and
the matching row lights up. Then press **Start check**. It tells you:

- whether the layout is **by position** or **by label**. By position means the Switch **B**,
  at the bottom, works like the Xbox **A**, so the buttons sit where they did on the Xbox
  controller.
- which button each back button copies.

If the page shows nothing at all, see [section 8](#8-if-the-controller-doesnt-work).

## 4. Back buttons

The two back buttons, **AGL** (left) and **AGR** (right), copy another button. The
controller does the copying itself, so the Mac, GeForce NOW and WoW just see that other
button pressed.

**Program one:**

1. Hold the **program button** on the back for 2–3 seconds until the light flashes.
2. Press the button you want to copy (A/B/X/Y, L/R, ZL/ZR or the D-pad).
3. Press **AGL** or **AGR**. The light stops flashing when it is saved.

The setting stays when the controller is turned off. To clear it, enter program mode and
hold the program button for 5 seconds.

**Recommended for WoW:** the right thumb is always on the right stick to steer the camera,
so the back buttons take over the face buttons you press while steering:

| Back button | Copies | Xbox equivalent | In WoW |
|---|---|---|---|
| **AGR** (right) | **B** (bottom) | A | Jump, without taking your thumb off the camera |
| **AGL** (left) | **Y** (left) | X | Your most-pressed face button (usually the main attack) |

Another option is to put the D-pad on them, for example **AGL = D-pad down**. That is handy
if you target with the D-pad. Copies can't be stick clicks: PowerA only allows
A/B/X/Y/L/R/ZL/ZR/D-pad.

## 5. GeForce NOW settings

These are in the app's **Settings > Streaming quality**. Use **Custom**:

- **Resolution:** your Mac's screen. Ultimate allows the MacBook's native resolution.
  Performance tops out at 1440p.
- **Frame rate:** **60 FPS**. The MacBook Air screen is 60 Hz, so 120 only uses more data.
- **VSync:** on, which removes tearing. **Adjust for poor network conditions:** on when
  playing away from home.
- **Session length:** Performance and Ultimate include 100 hours a month (since January
  2026). Sessions end after a few hours, and GeForce NOW warns you before it happens.

## 6. First time in WoW

1. Start WoW Forever in GeForce NOW. Turn the gamepad on in **Options > Gameplay > Gamepad**.
2. **One setup macro.** Open **Esc > Macros > New** and name it `Couch`. Paste this, put it
   on a bar, and click it once:

   ```
   /console GamePadEnable 1
   /console InputDeviceInterfaceStyle 1
   /console SoftTargetEnemy 1
   /console SoftTargetInteract 1
   /console synchronizeBindings 1
   /console synchronizeMacros 1
   /console synchronizeConfig 1
   ```

   This turns on the gamepad interface and soft targeting, which picks enemies and
   interactions without aiming. It also stores your keybinds, macros and settings on
   Blizzard's servers, so the next cloud computer gets them too.

   If WoW says it can't find the controller: turn Gamepad off in Options, press a controller
   button, then turn it back on. This happens when the controller connects after you are
   already in the game.
3. **Addons:** use the **Addons** button on WoW's page in GeForce NOW (or in its in-game menu) and tick the
   ones in [`addons.md`](addons.md). GeForce NOW remembers them and keeps them updated.
   Only addons on NVIDIA's list are possible. You can request others through the app's
   feedback.
4. **Handy macros** (account macros follow you everywhere):

   | Name | Macro |
   |---|---|
   | Mount | `/run if IsMounted() then Dismount() else C_MountJournal.SummonByID(0) end` (random favorite) |
   | Hearth | `/use Hearthstone` |
   | Leave | `/leavegroup` |

## 7. What carries over and what doesn't

| Thing | Carries over on GeForce NOW? |
|---|---|
| Keybinds, controller binds, macros | **Yes.** Blizzard's servers store them (the setup macro makes sure). |
| Graphics, gamepad and most game settings | **Yes**, through the same server sync. |
| Edit Mode layout (where bars and frames sit) | Usually yes (Blizzard keeps it with your account). If not, set it up once in Edit Mode. |
| Addons on NVIDIA's list, and their settings | Yes, stored in your GeForce NOW account. |
| Addons not on NVIDIA's list | No, they can't be installed. |
| The PC couch setup (CouchUI, CouchWheels, Spotify, Discord voice, lights) | No. Those are built for the PC. |

## 8. If the controller doesn't work

NVIDIA only officially supports **Xbox** and **PlayStation** controllers on the Mac. A
Switch-style controller may or may not work in their app. Try these in order:

1. **Update everything:** macOS, then the GeForce NOW app. Restart the app after the
   controller connects.
2. **Chrome instead of the app.** Chrome reads Switch controllers itself.
   - Open <https://play.geforcenow.com> in Chrome.
   - If `pad-test.html` works in Chrome, this works too.
   - To make it the default, run `wow-gfn setup` again after deleting
     `~/.config/wow-couch-gfn/config`, and pick **chrome**.
3. **System Settings > Game Controllers** (macOS 13+): check the Mac sees the controller.
   Any button changes made there are not guaranteed to reach GeForce NOW.
4. If nothing works, an **Xbox** or **PlayStation 5** controller is the sure path. The old
   Xbox One controller works too, over Bluetooth with macOS 11.1 or newer.

## 9. Button names

WoW shows Xbox button names. On this controller, by position:

| Switch | Xbox (WoW) | Where |
|---|---|---|
| B | A | bottom |
| A | B | right |
| Y | X | left |
| X | Y | top |
| L / R | LB / RB | bumpers |
| ZL / ZR | LT / RT | triggers |
| − / + | View / Menu | small middle buttons |
| AGL / AGR | whatever you copied | back |

If the test in section 3 says **by label**, the letters match instead and the positions
differ.

## 10. Commands

```
wow-gfn            start GeForce NOW (app or Chrome) and keep the Mac awake while it streams
wow-gfn setup      install / redo the setup (app or Chrome, optional WoW game-id)
wow-gfn doctor     what is ready and what isn't: controller, Wi-Fi band, power, GeForce NOW
wow-gfn test       controller test page
```

They live in `~/Applications/wow-couch-gfn/`. Settings are in
`~/.config/wow-couch-gfn/config`. To remove everything, delete those two folders and
`~/Applications/WoW Couch.app`.
