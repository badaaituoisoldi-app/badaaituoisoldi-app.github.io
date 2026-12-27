#!/bin/bash
# uso: inject.sh <it|en> — SOLO emulatore: scrive seed-<lingua>.json nello storage dell'app e la riapre
set -e
E=emulator-5554; ADB="$HOME/Android/Sdk/platform-tools/adb -s $E"; PKG=com.bada.aituoisoldi
W=$(cd "$(dirname "$0")" && pwd); DB=/data/data/$PKG/databases
$ADB shell am force-stop $PKG; sleep 2
rm -f "$W"/RKStorage*
for f in RKStorage RKStorage-wal RKStorage-shm; do $ADB pull $DB/$f "$W/$f" >/dev/null 2>&1 || true; done
python3 -I - "$1" "$W" <<'PY'
import sqlite3, json, sys
lang, W = sys.argv[1:3]
d = json.load(open(f'{W}/seed-{lang}.json'))
c = sqlite3.connect(W + '/RKStorage')
c.execute("delete from catalystLocalStorage where key like 'budget-%'")
for k, v in (('budget-prefs', d['prefs']), ('budget-2026', d['year'])):
    c.execute("insert into catalystLocalStorage(key,value) values(?,?)", (k, json.dumps(v, ensure_ascii=False)))
c.commit(); c.execute('pragma wal_checkpoint(truncate)'); c.execute('pragma journal_mode=delete'); c.close()
PY
U=$($ADB shell stat -c %u /data/data/$PKG | tr -d '\r')
$ADB push "$W/RKStorage" $DB/RKStorage >/dev/null
$ADB shell "rm -f $DB/RKStorage-wal $DB/RKStorage-shm; chown $U:$U $DB/RKStorage; restorecon $DB/RKStorage"
$ADB shell am start -n $PKG/.MainActivity >/dev/null
sleep 12
