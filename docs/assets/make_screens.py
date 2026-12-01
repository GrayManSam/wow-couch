"""Draw the README's terminal pictures from real `couch` output, with synthetic hardware.

Run from the repository root: python3 docs/assets/make_screens.py
Needs Rich. Writes docs/assets/deck-status.svg.

`bin/couch` is loaded as a module in a temporary home with a made-up Steam prefix, a made-up
TV on the dock and a made-up keyboard + mouse, so the pictures never show a real device, path
or account. The text is exactly what `couch` prints for that setup.
"""

import contextlib
import importlib.machinery
import importlib.util
import io
import os
import sys
import tempfile
from pathlib import Path
from typing import Any

from rich.console import Console
from rich.text import Text

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs/assets"
FAKE_HOME = "/home/deck"


def load_couch(home) -> Any:
    os.environ["HOME"] = home
    os.environ["COUCH_PLATFORM"] = "steamdeck"
    os.environ.pop("WOW_DIR", None)
    loader = importlib.machinery.SourceFileLoader("couch", str(ROOT / "bin/couch"))
    spec = importlib.util.spec_from_loader("couch", loader)
    assert spec is not None
    mod: Any = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


def fake_setup(home):
    wow = Path(home) / ".local/share/Steam/steamapps/compatdata/3184627150/pfx" / \
        "drive_c/Program Files (x86)/World of Warcraft/_forever_"
    acct = wow / "WTF/Account/EXAMPLE/Mega-Realm/Brightwind"
    acct.mkdir(parents=True)
    for a in ("EasyController", "Bartender4", "CouchUI", "CouchWheels", "CouchDeck", "Questie"):
        (wow / "Interface/AddOns" / a).mkdir(parents=True)
    (wow / "WTF/Config.wtf").write_bytes(b'SET renderScale "1"\r\n')
    (acct / "AddOns.txt").write_text("Bartender4: enabled\nEasyController: disabled\n")
    conf = Path(home) / ".config/gameprofile"
    conf.mkdir(parents=True)
    for f in (ROOT / "profiles").glob("*.cvars"):
        (conf / f.name).write_text(f.read_text())


def capture(fn):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        fn()
    return buf.getvalue()


def svg(name, prompt_lines, title):
    con = Console(record=True, width=134, file=io.StringIO(), force_terminal=True)
    for cmd, out in prompt_lines:
        t = Text()
        t.append("deck@steamdeck", style="bold green")
        t.append(":", style="white")
        t.append("~", style="bold blue")
        t.append("$ ", style="white")
        t.append(cmd, style="bold white")
        con.print(t)
        for line in out.rstrip("\n").splitlines():
            line = line.replace("🎮 ", "")               # the SVG font has no emoji
            line = "\u00a0" * (len(line) - len(line.lstrip(" "))) + line.lstrip(" ")
            style = "bright_white"
            if line.startswith(("Steam Deck", "WoW set up")):
                style = "bold yellow"
            elif "service not running" in line:
                style = "dim"
            con.print(Text(line, style=style))
        con.print()
    (OUT / name).write_text(con.export_svg(title=title))
    print(OUT / name)


def main():
    with tempfile.TemporaryDirectory() as home:
        fake_setup(home)
        c = load_couch(home)
        tv = ("DP-1", "LG TV SSCR2", 160, True)
        c.external_screens = lambda: [tv]
        c.controller_connected = lambda: None
        c.keyboard_mouse = lambda: ("Keychron K3", "Logitech MX Anywhere 3")
        c.deck_model = lambda: "Steam Deck OLED"
        c.run = lambda *a, **_: c.subprocess.CompletedProcess(a, 0, "active\n", "")
        real_caps = c.edid_caps
        c.edid_caps = lambda b: dict(real_caps(b"\0" * 128), native=(3840, 2160))
        c.Path.glob = (lambda orig: lambda self, pat: (
            iter([Path("/sys/class/drm/card1-DP-1/edid")]) if pat == "card*-DP-1/edid"
            else orig(self, pat)))(c.Path.glob)
        c.Path.read_bytes = (lambda orig: lambda self: (
            b"\0" * 128 if str(self).startswith("/sys/class/drm/card1-DP-1") else orig(self)))(
            c.Path.read_bytes)

        def clean(s):
            return s.replace(home, FAKE_HOME)

        c.write(c.CURRENT, "couch")
        docked = clean(capture(c.show))
        prep = clean(capture(c.wow_prep))
        c.external_screens = lambda: []
        c.keyboard_mouse = lambda: (None, None)
        c.write(c.CURRENT, "handheld")
        hand = clean(capture(c.show))
        prep_hand = clean(capture(c.wow_prep))
    svg("deck-status.svg", [("couch    # docked to the TV, keyboard + mouse on the dock", docked),
                             ("couch wow-prep    # what Steam's launch runs (deck-wow)", prep),
                             ("couch    # undocked, in the hand", hand),
                             ("couch wow-prep", prep_hand)],
        "couch on a Steam Deck")

if __name__ == "__main__":
    sys.exit(main())
