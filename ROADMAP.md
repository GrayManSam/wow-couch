# Roadmap: wow-couch (and govee-wow) on macOS and Windows

Today everything runs on **Linux (Fedora + GNOME, PipeWire, systemd)** with WoW under
GE-Proton. This roadmap gets the same couch experience on **Windows** and **macOS**: plug the
laptop into a TV and the screens, sound, controller and WoW all switch on their own.

Status: plan only (2026-11-18). Nothing below is implemented yet.

## Where we start

About 6,300 lines in `bin/` plus the addons. Only the WoW addons and the Govee LAN protocol are
portable today; everything else talks to a Linux-only layer:

| Layer the scripts use today | Used by | Linux-only piece |
|---|---|---|
| Displays: mutter D-Bus, `gdctl`, EDID in `/sys/class/drm`, lid in `/proc/acpi` | `couch` | yes |
| Audio: PipeWire, `pactl`, `pw-*`, filter-chain EQ, EasyEffects | `couch`, `audio`, `wow-music`, `xbox-headset` | yes |
| Controller in / input out: evdev + uinput, hidraw udev rule | `pad`, `xbox-bt-tune` | yes |
| Windows of other apps: `xdotool`, XGetImage | `battlenet`, `wow-recruit`, `govee-wow` | yes (X11) |
| Background services: systemd user units | all daemons | yes |
| Desktop glue: `gsettings`, `dconf`, GNOME extension, `notify-send`, `secret-tool` | `pad`, `couch`, `discord-voice` | yes |
| Screen + audio capture: xdg ScreenCast portal, `parec` | `govee-wow` | yes |
| Game launch: umu-run + GE-Proton, Wine window quirks | `battlenet` | yes (not needed elsewhere) |
| WoW files: `Config.wtf`, `AddOns.txt`, combat log | `couch wow-prep`, `govee-wow` | **portable** (paths differ) |
| Addons: CouchUI, CouchWheels, CouchLights | WoW | **portable** |
| Govee LAN API (UDP), Discord RPC (IPC socket) | `govee-wow`, `discord-voice` | **portable** (Discord pipe path differs) |

Good news on the other platforms: **WoW and Battle.net run natively** (no Proton, no Wine window
crashes, no launcher watchdog), and **Xbox controllers work out of the box** (no `xone`, no
udev rule). A lot of the Linux code exists only to work around Linux.

## Target feature matrix

| Feature | Linux (today) | Windows | macOS |
|---|---|---|---|
| TV detection from EDID | ✅ | ✅ registry / WMI EDID | ✅ IOKit `IODisplayEDID` |
| TV-only when the lid closes | ✅ | ✅ lid event + `SetDisplayConfig` | ⚠️ macOS clamshell mode does this itself (needs power + external input device) |
| Per-TV mode / refresh / scale | ✅ | ✅ `SetDisplayConfig`; scale via the (undocumented) DPI API | ✅ CoreGraphics display modes (scale = HiDPI mode choice) |
| HDR on/off per TV | ✅ | ✅ `DisplayConfigSetDeviceInfo` (advanced color) | ⚠️ no public API: report only, user toggles in Settings |
| Underscan for TVs that crop | ✅ | ⚠️ GPU driver panel only (AMD/NVIDIA/Intel APIs) | ⚠️ private API: report + how-to |
| Sound to the TV automatically | ✅ | ✅ default endpoint (`IPolicyConfig`, undocumented but stable) | ✅ CoreAudio default device |
| Couch-TV dialog EQ for all apps | ✅ EasyEffects | ✅ Equalizer APO config per device | ✅ AU graph on a Core Audio process tap (macOS 14.2+) or eqMac |
| Spotify music EQ per output | ✅ PipeWire filter-chain | ⚠️ needs a virtual cable (VB-Cable) + APO chain, or skip per-app | ✅ process tap on Spotify only (macOS 14.2+) |
| Controller drives the desktop (`pad`) | ✅ | ✅ SDL2 in + `SendInput` out | ✅ GameController / SDL2 in + `CGEvent` out (Accessibility permission) |
| On-screen keyboard from the controller | ✅ | ✅ `osk.exe` / TabTip | ✅ Accessibility Keyboard |
| Controller headset = TV + headset | ✅ (xone) | ✅ native over USB / Wireless Adapter | ❌ macOS has no Xbox headset audio |
| WoW per-profile CVars + addons | ✅ | ✅ | ✅ |
| WoW launcher | ✅ umu + Proton | ✅ `Battle.net.exe --exec="launch WoW"` | ✅ `battlenet://` / `open -a` |
| Spotify with WoW (`wow-music`) | ✅ Soloist / desktop app | ✅ desktop app via media session (SMTC) or Web API | ✅ desktop app via AppleScript |
| Discord voice from the controller | ✅ | ✅ IPC pipe `\\.\pipe\discord-ipc-0` | ✅ IPC socket in `$TMPDIR` |
| Discord overlay | ✅ Discover | ✅ Discord's own overlay | ❌ none available |
| Background services | ✅ systemd | ✅ Task Scheduler (at logon) | ✅ launchd LaunchAgents |
| Govee lights from the game screen | ✅ portal capture | ✅ Windows.Graphics.Capture / DXGI | ✅ ScreenCaptureKit (permission) |
| Govee lights from the music | ✅ `parec` | ✅ WASAPI loopback | ✅ ScreenCaptureKit audio (macOS 13+) |
| Recruit `/ginvite` typing | ✅ | ❌ not ported (see Risks) | ❌ not ported |

✅ planned, ⚠️ partial or workaround, ❌ not planned.

## Architecture change (do this first)

Move from loose scripts to one Python package with **shared logic and per-OS backends**:

```
wowcouch/
  core/        profiles state machine, TV rules + EDID parser, EQ curves, WoW prep,
               config paths, music logic         <- shared, no OS calls
  platform/
    base.py    interfaces: Displays, Audio, Controller, Desktop, Services, Media, Capture
    linux/     today's code moved behind the interfaces (gdctl/D-Bus, pactl, evdev, systemd)
    windows/   ctypes / comtypes / pywin32 implementations
    macos/     pyobjc implementations + a small signed Swift helper where Python can't reach
  cli.py       `couch`, `pad`, `wow-music`, ... stay as the same commands
```

Rules:
- `core/` never imports an OS module; each backend is chosen once at startup.
- Linux keeps its **stdlib-only** promise; Windows/macOS may add dependencies (`pyobjc`,
  `comtypes`, `pygame-ce`/SDL2), installed with the package.
- The bash scripts (`audio`, `battlenet`, `xbox-bt-tune`) become Python so they can be shared.
- Config and state move to `platformdirs` locations (`~/.config` on Linux stays as is).

## Phases

### Phase 0: Foundations (2-3 weeks, Linux only, nothing changes for the user)
1. Create `wowcouch/` and move pure logic out of `couch`, `wow-music`, `pad` into `core/`:
   EDID parsing, mode / scale / HDR planning, EQ curve tables, output classification,
   `wow-prep` file editing, Spotify smart-mode logic.
2. Define the platform interfaces; wrap today's Linux code as `platform/linux`.
3. Port `audio` and `battlenet` (bash) to Python on top of the interfaces.
4. Unit tests for `core/` with fake backends (EDID samples from real TVs, fake sink lists,
   fake `Config.wtf`). GitHub Actions matrix: ubuntu / windows / macos run lint + `core` tests.
5. WoW install discovery per OS (`_retail_` / `_classic_` / custom path; Windows registry,
   macOS `/Applications/World of Warcraft`).
6. **Exit criteria:** Linux behaves exactly as before (same commands, same services);
   CI green on all three OSes for `core/`.

### Phase 1: Windows MVP (4-6 weeks)
Windows first: the biggest WoW audience and the most complete APIs.
1. Displays: EDID from the registry, `QueryDisplayConfig`/`SetDisplayConfig` for TV-only,
   mode, refresh and HDR; lid open/close via `GUID_LIDSWITCH_STATE_CHANGE`, and set the lid
   action to "Do nothing" while a TV is connected (`powercfg`, with consent).
2. Audio: default endpoint switching; **Equalizer APO** configs generated from the same
   curve tables (Couch-TV, Couch-TV-Night, music curves per device).
3. WoW: launcher via Battle.net, `wow-prep`, addons install into the Windows AddOns folder.
4. Services: one `wowcouch` background agent registered in Task Scheduler at logon;
   toast notifications.
5. Controller desktop mode: SDL2 input, `SendInput` output, pause while a game is focused
   (same rule as today), on-screen keyboard.
6. `install.ps1` (per-user, no admin except the optional power setting).
7. **Exit criteria:** plug in a TV, close the lid, the TV comes up right, sound moves with
   the dialog EQ, WoW launches with the couch profile, the controller drives the desktop.

### Phase 2: macOS MVP (4-6 weeks)
1. Displays: EDID via IOKit, CoreGraphics mode/refresh; rely on built-in clamshell mode for
   lid-closed (detect `AppleClamshellState`, tell the user if power/keyboard is missing);
   HDR and underscan reported with how-to steps.
2. Audio: CoreAudio default device; EQ through a small Swift helper hosting `AUNBandEQ`
   on a **process tap** (macOS 14.2+): system-wide Couch-TV chain plus a Spotify-only tap
   for the music curves. Fallback for older macOS: document eqMac.
3. Controller: GameController framework / SDL2 in, `CGEvent` out; first-run flow for the
   Accessibility and Input Monitoring permissions.
4. Services: launchd LaunchAgent; notifications via `UNUserNotificationCenter` (helper) or
   `osascript`.
5. WoW + Spotify: native Battle.net launch; Spotify control through AppleScript.
6. Signing/notarization for the Swift helper (needs an Apple Developer ID).
7. **Exit criteria:** same as Windows, on a MacBook in clamshell mode.

### Phase 3: govee-wow on Windows and macOS (3-4 weeks)
1. Capture backends behind one interface: Windows.Graphics.Capture (or DXGI duplication),
   ScreenCaptureKit; read only the CouchLights strip area like today.
2. Music-reactive input: WASAPI loopback (Windows), ScreenCaptureKit audio (macOS).
3. Combat-log path per OS; Govee LAN UDP unchanged.
4. Services as in phases 1-2.

### Phase 4: Parity and polish (ongoing)
- Spotify music EQ per output on Windows (virtual-cable routing, opt-in).
- Underscan via GPU vendor APIs on Windows (AMD ADLX, NVIDIA NVAPI) where available.
- Discord voice on both (only the IPC path changes); controller headset on Windows.
- One installer per OS (MSIX or Inno Setup; Homebrew tap / signed pkg), auto-update.
- Docs: per-OS README sections, permissions screenshots, troubleshooting (`couch doctor`).

## Testing plan
- **Unit:** `core/` everywhere in CI (fakes for every backend).
- **Backend smoke tests:** Windows runner can exercise audio/registry reads; macOS runner
  the CoreGraphics/CoreAudio queries. Display switching and HDMI need real hardware.
- **Hardware matrix:** at least one 4K HDR TV and one older 1080p TV that overscans (both
  exist here), Bluetooth and USB Xbox controller, AirPods + a BT speaker for the EQ classes.
- A Windows 11 VM is fine for install/service/WoW-prep tests; display and audio paths need a
  real Windows laptop on HDMI. macOS needs a real Mac (Apple Silicon).

## Risks and open questions
- **Blizzard rules.** Anything that reads the game screen and sends keys into WoW looks like a
  bot. The Recruit `/ginvite` typing (`wow-recruit`, `govee-wow` recruit) is **not ported**;
  consider removing it on Linux too. `pad` must keep pausing while a game is focused.
  Run the WoW rules review before each platform release.
- **Undocumented Windows APIs** (default-endpoint `IPolicyConfig`, DPI scaling): stable for
  years but may change; keep fallbacks.
- **macOS:** no public HDR/underscan API; process taps need macOS 14.2+; permissions
  (Accessibility, Input Monitoring, Screen Recording) must be granted by hand.
- **Spotify Soloist** availability on Windows/macOS is unverified: use the desktop app
  (SMTC / AppleScript) or the Web API (Spotify Connect) there.
- **Code signing:** a signed Swift helper and Windows installer need paid certificates.
- **Effort:** roughly 4-5 months part-time to reach Phase 3; Phase 0 is the part that makes
  everything after it cheaper.

## First tickets
1. Create `wowcouch/core/edid.py` from `couch` (`edid_caps`) with tests on stored EDID samples.
2. Move the EQ curve tables (Couch-TV, music per output) into `core/curves.py` as data that
   EasyEffects, PipeWire filter-chain, Equalizer APO and AUNBandEQ generators all read.
3. Define `platform/base.py` interfaces and wrap Linux display + audio.
4. CI matrix with lint + `core` tests on ubuntu / windows / macos.
5. Spike: Windows `SetDisplayConfig` TV-only + HDR toggle from Python (ctypes), 1 week.
6. Spike: macOS process tap + AUNBandEQ Swift helper on Spotify only, 1 week.
