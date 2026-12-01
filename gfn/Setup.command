#!/bin/bash
# Double-click on the Mac (first time: right-click > Open). Installs WoW Couch for GeForce NOW.
cd "$(dirname "$0")" && bash ./wow-gfn setup
echo
read -r -p "Done - press Enter to close."
