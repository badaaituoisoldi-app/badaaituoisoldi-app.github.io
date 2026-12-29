# Bada! — ai tuoi soldi · sito ufficiale

Landing page dell’app Android Bada!, in italiano e inglese. Due pagine HTML scritte a mano e un unico `styles.css` condiviso, entro 12.000 byte: nessuna build, JavaScript, dipendenza di produzione, richiesta a servizi di terzi o font esterno. Il tema segue il sistema tramite `prefers-color-scheme`.

La nuova versione è preparata su un branch dedicato per una pull request verso `main`. Il merge pubblica il sito: la consegna di questa revisione non comprende il merge né la pubblicazione.

## Avvio locale

Dalla radice del repository, servi anche il percorso di progetto usato da GitHub Pages:

```sh
mkdir -p /tmp/bada-preview
ln -s "$(pwd)/site" /tmp/bada-preview/Bada-ai-tuoi-soldi
python3 -m http.server 8000 --directory /tmp/bada-preview
```

Se il collegamento esiste già, verifica che punti alla cartella `site/` di questo checkout e riusalo. Apri <http://127.0.0.1:8000/Bada-ai-tuoi-soldi/> oppure <http://127.0.0.1:8000/Bada-ai-tuoi-soldi/en/>. Gli asset hanno percorsi relativi; non aprire l’HTML separandolo dalla cartella `site/`.

## Struttura

- `site/index.html` e `site/en/index.html`: pagine italiana e inglese, metadati e contenuti equivalenti. Le schermate restano italiane, con una nota nella pagina inglese.
- `site/styles.css`: layout, font locale, tema chiaro/scuro di sistema e focus visibile. Il `body` ha uno sfondo esplicito. Tutte le misure sono in `rem` (i punti di rottura in `em`), così seguono la dimensione del testo scelta nel browser; sopra 1600 e 2200 px di larghezza la radice cresce a 18 e 20 px e tutto scala con lei. Spaziature, dimensioni del testo e raggi usano i token su `:root`: `--s1`…`--s8` (0,25…4 rem, cioè 4…64 px a 16 px), `--f1`…`--f5` (13, 16, 21, 27, 32 px), `--fh1` e `--fh2` per i titoli, `--r1`…`--r4` (3, 10, 14, 24 px). I punti di rottura sono due: 900 px (apertura e prove su una colonna) e 700 px (telefono: i telefoni dell’apertura escono dal bordo della sezione e le tre schermate scorrono di lato con aggancio).
- `site/assets/screenshots/*.webp`: schermate vere dell’app 2.0 (Mese, Anno, Obiettivi), ingrandimenti ritagliati dalle stesse catture (`z-*`) e il widget grande; tutto in chiaro e scuro, italiano e inglese. Come rifarle: `originals/app-2026-12-27/LEGGIMI.md`.
- `site/assets/icon.png`: icona ufficiale per testata, favicon e Apple touch icon.
- `site/assets/feature-graphic.png`: grafica in evidenza fornita dal titolare.
- `site/assets/og-image.jpg`: anteprima Open Graph/Twitter (1200 × 630), la stessa grafica ingrandita con pochi pixel di sfondo tagliati ai lati. La usano anche le informative.
- `site/assets/fonts/`: DM Sans locale, precaricato con `font-display: swap`, e licenza OFL.
- `site/sitemap.xml`: le due pagine pubbliche e le cinque informative sulla privacy (stesso dominio, repository `bada-privacy`), con `lastmod` da aggiornare quando una pagina cambia. `site/robots.txt` indica la sitemap ai motori di ricerca. `.nojekyll` mantiene la pubblicazione statica.
- `site/googled1ab6881418e76fe.html` e la copia identica `site/en/googled1ab6881418e76fe.html`: file di verifica della proprietà per Google Search Console (una riga, 53 byte, come li ha dati Google; il primo per `https://badaaituoisoldi-app.github.io/`, il secondo per una proprietà sulla sola pagina inglese `…/en/`). Non vanno cancellati né modificati: Google li ricontrolla ogni tanto. Non stanno nella sitemap.
- `originals/`: i sei poster PNG ricevuti, i PNG sorgente delle schermate (`app-2026-10-19/`) e gli scatti grezzi del widget (`widget-2026-11-29/`, con `crop.py` e le note), esclusi dalla cartella pubblicata, con i dati di prova e gli script che le hanno prodotte.
- `scripts/check_site.py`: guardia dei file da pubblicare.
- `scripts/play_links.py`: formato unico dei collegamenti a Google Play e verifica degli URL scritti nell’HTML.
- `tests/browser.cjs`: controlli Playwright e axe.
- `docs/SOURCES.md`, `docs/ROADMAP.md`, `docs/VALIDATION.md`: fonti, percorso della ricostruzione e verifiche effettivamente eseguite.

La pagina riprende lo stile della scheda Play 2.0 (viola e notte, titoli bianchi grandi): apertura con un telefono e il disponibile ingrandito; tre fatti sulla privacy con «Come verificarlo»; anno, obiettivi, widget e importazione CSV; Ritmo su fondo scuro; domande e limiti in `<details>` nativi; invito finale. Tre pulsanti verso Google Play (apertura, dopo Ritmo, fine). Niente JavaScript né JSON-LD: i dati strutturati (`MobileApplication`) sono attributi `itemprop` nell’HTML. L’interruttore Chiaro/Scuro, solo CSS (radio + `:root:has()`, nascosto dove `:has()` non c’è), forza il tema di pagina e schermate e non ricorda la scelta. Le animazioni (ingresso dell’apertura, sollevamento dei pulsanti) e lo scorrimento morbido valgono solo con `prefers-reduced-motion: no-preference`.

## Immagini e come rifarle

Scatti veri dell’app 2.0 su un emulatore Android, con dati inventati: non ritagli dei poster (che restano in `originals/` e non sono usati nella pagina). Metodo, dati e script sono in `originals/app-2026-12-27/`. Vanno rifatte a ogni cambio grafico dell’app. Ogni file resta sotto i 100.000 byte (la guardia lo impone). Le cartelle `app-2026-10-19/` e `widget-2026-11-29/` documentano le immagini delle versioni precedenti.

`site/assets/icon.png` è il PNG 192 × 192 già presente su `main`, invariato in questa revisione, verificato rispetto all'icona ufficiale 1024 × 1024 dell'app ridimensionata con Pillow `Image.Resampling.LANCZOS`. Il marchio non viene ridisegnato: il sorriso è il punto esclamativo di «Bada!». La feature graphic resta l'originale fornito.

## Collegamenti Google Play

Il formato UTM si mantiene in un solo punto, `scripts/play_links.py`; il sito continua a contenere quattro normali link HTML, senza script nel browser. `data-play` identifica pagina e posizione: `home-hero`, `home-fine`, `en-hero`, `en-fine`.

```sh
python3 scripts/play_links.py
python3 scripts/play_links.py --write
```

Il primo comando verifica gli URL, il secondo li aggiorna. `utm_source=sito` e `utm_campaign=<pagina>-<posizione>` distinguono i collegamenti; il riconoscimento di questa forma da parte di Play Console non è verificato. I badge ufficiali sono ancora da aggiungere: il download da Google è stato bloccato con HTTP 403. Al loro posto ci sono link testuali funzionanti, non badge ricostruiti.

## Verifiche

Il sito non richiede Node. I soli strumenti di test si installano fuori dal repository, senza scaricare un browser:

```sh
PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 npm install --prefix /tmp/bada-tools --cache /tmp/bada-npm-cache playwright@1.56.1 @axe-core/playwright@4.10.2
NODE_PATH=/tmp/bada-tools/node_modules CHROMIUM_PATH=/usr/bin/chromium node tests/browser.cjs
python3 scripts/check_site.py site
python3 scripts/play_links.py
```

La suite richiede il server sulla porta 8000 al percorso `/Bada-ai-tuoi-soldi/`. `SITE_URL` consente di cambiarlo. `CHROMIUM_PATH` punta al Chromium dell’ambiente: `/usr/bin/chromium` o `/opt/pw-browsers/chromium`, secondo dove è installato. Non eseguire `playwright install`.

La suite verifica entrambe le lingue, a 320, 390 e 1440 px in chiaro e scuro: niente scorrimento orizzontale, tutte le immagini caricate anche dopo scorrimento, un solo H1, parametri UTM su ogni link Play, assenza di script e richieste script, axe WCAG 2 A/AA e 2.1 AA. Separatamente vanno guardate le pagine a 320, 390, 768 e 1440 px in entrambi i temi e misurati i byte realmente caricati alla prima schermata e a pagina intera. `docs/VALIDATION.md` registra risultati e limiti, senza dedurli dai soli sorgenti.

La guardia rifiuta file `.js` anche maiuscoli, `<script` nei contenuti testuali serviti e ogni file sopra 100.000 byte, con l’unica eccezione di `site/assets/feature-graphic.png`, e i segnaposto visibili negli HTML: «da aggiungere», «da completare», «to be added», «to be completed», «TODO», «lorem» o una parentesi quadra seguita da maiuscole, ammessi solo dentro i commenti HTML. Le immagini binarie non vengono interpretate come testo. La guardia è stata provata con fixture temporanee: JavaScript, script inline e SVG, file sovradimensionati e falsa eccezione fuori da `assets/` sono stati respinti; le fixture valide sono passate. Il limite di 12.000 byte del CSS non lo controlla nessuno script: misuralo con `wc -c site/styles.css` prima della consegna.

## Pubblicazione e punti aperti

Il workflow `.github/workflows/pages.yml` pubblica esclusivamente `site/`, dopo la guardia, a ogni push su `main`; conserva anche l’avvio manuale. Le pagine di destinazione sono <https://badaaituoisoldi-app.github.io/> e `/en/`. `originals/`, test e documentazione non vengono caricati su Pages. Per questa revisione prepara una pull request e attendi il merge deciso dal titolare.

Restano espliciti la frase personale di Antonio, i badge ufficiali, la trascrizione esatta delle eventuali voci di rete nella scheda Play, il report Exodus non disponibile, la forma UTM non verificata e lo screenshot iniziale da aggiornare. Nessuna dichiarazione «zero tracciatori secondo Exodus» viene pubblicata. L’accesso a `github.io` e a Google Play è bloccato da questo ambiente: non sono verificati né il sito pubblico né la scheda corrente dello store. Le fonti, la distinzione tra app 1.2.1 e 1.2.2 e le cautele sul backup sono in `docs/SOURCES.md`.
