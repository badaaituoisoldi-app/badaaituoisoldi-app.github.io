# uso: bash giro.sh <taglia> — SOLO emulatore: scatta il widget per le quattro serie
cd "$(dirname "$0")"
source ./hi.sh
for S in ${SERIE:-it2 it2dk eu eudk}; do
  case $S in it2*) L=it-IT ;; *) L=en-US ;; esac
  $A shell input keyevent KEYCODE_HOME
  $A shell cmd locale set-app-locales com.bada.aituoisoldi --locales $L
  ./inject.sh $S >/dev/null 2>&1; sleep 5
  $A shell input keyevent KEYCODE_HOME; sleep 3; $A shell input keyevent KEYCODE_HOME; sleep 3
  $A shell input swipe 950 1000 100 1000 250; sleep 7; pulita; sleep 3
  scatta w-$1-$S
  b=$(dump | grep -F 'content-desc="Bada! ·' | head -1 | sed -E 's/.*"\[([0-9]+),([0-9]+)\]\[([0-9]+),([0-9]+)\]"/\1 \2 \3 \4/'); echo "$1 $S $b" | tee -a riquadri.txt
done
