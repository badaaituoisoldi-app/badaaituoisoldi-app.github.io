#!/bin/bash
# uso: scatti-grandi.sh <it2|it2dk|eu|eudk> — SOLO emulatore a 2160x4800, densità 840: Mese, Ritmo, badge, Obiettivi, Anno, Importazione
S=$1; W=$(cd "$(dirname "$0")" && pwd); source "$W/hi.sh"
case $S in it2*) LOC=it-IT; SET="Ripristina, esporta, importa"; IMP="Importa movimenti"; CANC=Annulla; SCARTA=Scarta; CARTA="I tuoi badge: " ;;
           eu*)  LOC=en-US; SET="Restore, export, import"; IMP="Import transactions"; CANC=Cancel; SCARTA=Discard; CARTA="Your badges: " ;;
           *) echo "serie sconosciuta: $S"; exit 1 ;; esac
$A shell cmd locale set-app-locales com.bada.aituoisoldi --locales $LOC
$A push "$W/estratto2-$S.csv" /sdcard/Download/estratto2-$S.csv >/dev/null
"$W/inject.sh" $S >/dev/null || exit 1
sleep 8; pulita
vai(){ $A shell input tap $1 4612; sleep ${2:-8}; }
vai 828; scatta mese-$S
vai 1080
if dump | grep -q -E "less to split|meno da dividere|Non ora|I’ll change them|Li cambio io|Ti propongo|I suggest"; then $A shell input tap 1080 600; sleep 5; fi
scatta ritmo-$S
tocca "$CARTA"; sleep 8; scatta badge-$S
$A shell input keyevent KEYCODE_BACK; sleep 5
vai 576; scatta obiettivi-$S
vai 1332 8; $A shell input swipe 1080 3800 1080 1000 900; sleep 6; scatta anno-$S
vai 1584; tocca "$SET"; sleep 6; tocca "$IMP"; sleep 9
if ! dump | grep -q "estratto2-$S.csv"; then tocca "Show roots"; tocca "Mostra nodi principali"; sleep 3; tocca "Download"; sleep 4; fi
tocca "estratto2-$S.csv"; sleep 12; scatta import-$S
tocca "$CANC"; sleep 3; tocca "$SCARTA"; sleep 4
