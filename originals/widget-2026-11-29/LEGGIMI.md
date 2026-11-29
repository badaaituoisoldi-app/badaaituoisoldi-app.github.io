# Esempi del widget (29 novembre 2026)

Le dodici immagini `site/assets/screenshots/widget-*.webp` (piccolo, medio e grande, chiaro e scuro,
italiano e inglese) sono ritagli di scatti veri dell'emulatore, non rendering.

- **App:** Bada! 1.3.0 (versionCode 22), costruita con `eas build --local`, installata su un emulatore
  Android 14 (720 × 1600, 320 dpi, quindi 2×). Data dell'emulatore: 19 ottobre 2026, 12:00.
- **Dati:** gli stessi di `../app-2026-10-19/seed.cjs` (stipendio 1.850 €, margine 8%, quattro spese fisse,
  due obiettivi), così il «Disponibile reale» del widget, **346,43 €**, coincide con la schermata Mese
  già sul sito. Due spese hanno cambiato categoria (stessi importi, stessi totali): «Aperitivo» (22 €)
  è diventato «Pranzo con i colleghi» e «Cinema» (21,28 €) «Cena in pizzeria». Senza questa modifica le
  scorciatoie del widget grande sarebbero state «Aperitivi e snack fuori» e «Cinema, teatro e musei», e
  nel widget i nomi lunghi vengono tagliati con i puntini.
- **Come:** lingua e tema (`it`/`en`, `light`/`dark`) si impostano nelle preferenze, l'app si riavvia e si
  lascia (così pubblica lo snapshot per il widget). I tre widget stanno nella stessa Home: medio in alto,
  piccolo al centro, grande in basso, ridimensionati dal launcher. Le icone di Gmail, Foto e YouTube sono
  state nascoste con `pm hide` per liberare le righe. Gli scatti grezzi sono `raw-<lingua>-<tema>.png`.
- **Ritaglio:** `crop.py` ritaglia i tre widget con i riquadri di `bounds.json`, arrotonda gli angoli
  con trasparenza (raggio 16dp) e salva WebP senza perdita. I file restano sotto i 22 KB.

Limiti: sono schermate di un emulatore, non di un telefono; i widget dei launcher dei produttori
possono avere un contorno diverso. Vanno rifatte a ogni cambio grafico del widget.
