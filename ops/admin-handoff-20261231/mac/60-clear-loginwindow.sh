#!/bin/bash
# Clear loginwindow persistent-app restoration immediately before physical power-off.
# Run in a real Terminal as quy (no sudo needed) or with sudo (runs defaults as quy).
# This is defense-in-depth; active loginwindow may repopulate the list while a GUI
# session is running, so verify after the no-login cold boot.
set -euo pipefail
umask 077
if [[ -t 0 && -t 1 ]]; then :; else echo "ERROR: run in a real Terminal." >&2; exit 1; fi
if [[ "${EUID:-$(id -u)}" -eq 0 ]]; then
  if ! id -u quy >/dev/null 2>&1; then echo "ERROR: user quy missing" >&2; exit 1; fi
  /usr/bin/sudo -H -u quy /usr/bin/defaults -currentHost write com.apple.loginwindow TALAppsToRelaunchAtLogin -array
  /usr/bin/sudo -H -u quy /usr/bin/defaults write com.apple.loginwindow TALAppsToRelaunchAtLogin -array
  /usr/bin/sudo -H -u quy /usr/bin/defaults write com.apple.loginwindow TALLogoutSavesState -bool false
else
  [[ "$(id -un)" == "quy" ]] || { echo "ERROR: run as user quy or with sudo." >&2; exit 1; }
  /usr/bin/defaults -currentHost write com.apple.loginwindow TALAppsToRelaunchAtLogin -array
  /usr/bin/defaults write com.apple.loginwindow TALAppsToRelaunchAtLogin -array
  /usr/bin/defaults write com.apple.loginwindow TALLogoutSavesState -bool false
fi
echo "Cleared TALAppsToRelaunchAtLogin and set TALLogoutSavesState=false for quy."
echo "Do not start any GUI apps before physical shutdown; power off / restart immediately for the no-login test."
