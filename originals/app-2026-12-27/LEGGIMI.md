# Schermate e widget della 2.0 (27 dicembre 2026)

Scatti veri di **Bada! 2.0.0 (versionCode 24)** su un emulatore Android 14 (AVD con accesso root), data
19 novembre 2026, 12:00, barra di stato in modalità dimostrativa. Dati inventati: stipendio 1.850 €,
margine 8%, spese fisse, tre obiettivi, un anno di movimenti, Ritmo già avviato. Il «Disponibile reale» è
**374,02 €** in tutte le schermate e nei widget. Italiano (`it2`) e inglese (`eu`), sempre in euro; `dk` è
il tema scuro.

- `schermate/`: Mese, Ritmo, badge, Obiettivi, Anno e revisione dell'importazione, 2160 × 4800 px
  (`wm size 2160x4800`, `wm density 840`), WebP senza perdita.
- `widget/`: i formati del widget ritagliati dagli scatti della Home a 1080 × 2400, densità 420. La
  pagina usa solo quello grande.
- `immagini.py`: scrive i WebP in `site/assets/screenshots/`, compresi gli ingrandimenti (`z-*`).

## Rifare gli scatti (solo emulatore, mai un telefono)

1. `adb root`, `settings put global auto_time 0`, `date 111912002026.00`,
   `settings put global sysui_demo_allowed 1`, poi le misure qui sopra.
2. `python3 seed2.py`.
3. `./scatti-grandi.sh it2` (e `it2dk`, `eu`, `eudk`): gli scatti finiscono in `hi/`.
4. `python3 immagini.py --importa`.
5. Widget: si aggiunge da Mese («Aggiungi»), si ridimensiona a mano sulla Home a 1080 × 2400 e si lancia
   `bash giro.sh large`, che annota il riquadro in `riquadri.txt`.
6. A fine lavoro: `wm size reset`, `wm density reset`, `settings put global auto_time 1`.

I tocchi degli script sono a coordinate fisse e i riquadri di `immagini.py` dipendono dall'impaginazione
dell'app: dopo un cambio grafico controllare scatti e ritagli.
