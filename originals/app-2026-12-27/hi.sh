# Aiuti per le catture a 2x sull'emulatore (mai sul telefono). Uso: source hi.sh
A="$HOME/Android/Sdk/platform-tools/adb -s emulator-5554"
HI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/hi"; mkdir -p "$HI"
dump(){ $A shell uiautomator dump /sdcard/ui.xml >/dev/null 2>&1; $A shell cat /sdcard/ui.xml | grep -o '\(text\|content-desc\)="[^"]\+"[^>]*bounds="[^"]*"' | sed -E 's/ (resource-id|class|package|content-desc|checkable|clickable).*bounds=/ /'; }
at(){ dump | grep -F "\"$1" | head -1 | sed -E 's/.*"\[([0-9]+),([0-9]+)\]\[([0-9]+),([0-9]+)\]"/\1 \2 \3 \4/' | awk '{print int(($1+$3)/2), int(($2+$4)/2)}'; }
tocca(){ p=$(at "$1"); [ -n "$p" ] && $A shell input tap $p; echo "tocco $1: ${p:-NON TROVATO}"; }
scatta(){ $A exec-out screencap -p > "$HI/$1.png"; echo "scatto $1"; }
pulita(){ d(){ $A shell am broadcast -a com.android.systemui.demo -e command "$@" >/dev/null; }; d enter; d clock -e hhmm 1200; d battery -e level 100 -e plugged false; d network -e airplane hide -e wifi show -e level 4 -e fully true -e mobile show -e datatype none -e level 4; d notifications -e visible false; d status -e volume hide -e bluetooth hide -e location hide -e alarm hide -e zen hide; }
