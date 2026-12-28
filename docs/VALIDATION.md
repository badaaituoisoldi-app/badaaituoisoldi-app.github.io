# Verifica del sito

## Schermate intere e due telefoni, 19 ottobre 2026

Le quattro immagini ritagliate dai poster sono sostituite da otto schermate
intere dell'app (Mese, Entrate/uscite, Obiettivi, Importazione; chiaro e scuro),
780 × 1688 px, WebP lossless, da 31 a 57 KB l'una, 340 KB in totale caricati
dalla pagina. Le fa la versione web di Expo servita da Metro (vedi README); sono
screenshot del rendering web, non di un telefono. L'apertura mostra Mese chiara
e scura sovrapposte; le tre funzioni sono tre telefoni in fila con titolo e riga
sotto (sul telefono scorrono di lato con aggancio) e seguono il tema del
visitatore con due link per schermata, e l'interruttore Chiaro/Scuro dell'intestazione (solo CSS, radio +
`:root:has(#tema-scuro:checked)`; non ricorda la scelta, senza JavaScript) forza
il tema di pagina e schermate, con l'interruttore ITA/ENG accanto; la pagina inglese
usa le stesse schermate in inglese (`*-en.webp`, dati e copione in
`originals/app-2026-10-19/en/`). Il test del browser prova l'interruttore
in tutte le combinazioni di tema di sistema e lingua, con axe anche sul tema
opposto forzato. Il testo sotto il titolo torna visibile anche su
telefono, i tre segni di fiducia stanno sotto il pulsante e «Solo Android» resta
solo nella riga d'apertura.

`tests/browser.cjs`: **12 combinazioni superate** (320, 390, 1440 px; chiaro e
scuro; IT ed EN), compresa axe. `check_site.py` e `play_links.py` superati.
CSS: **9.068 byte**.

Guardato a 320, 360, 390, 412, 600, 768, 820, 1024, 1280, 1440, 1920, 2560 px e
in orizzontale 844 × 390 e 915 × 412: nessuno scorrimento orizzontale della
pagina e nessun tocco sotto 44 px. Con la dimensione del testo del browser al
150% a 390 px non c'è overflow. Sopra 1600 e 2200 px la radice cresce a 18 e
20 px; a 1920 e 2560 px i telefoni sono 306 e 340 px di larghezza.

Non misurato: il peso della sola prima schermata (con `networkidle` anche le
immagini sotto la piega risultano già scaricate), la pagina vista su un
telefono vero, la resa dei font nelle schermate rispetto all'app sul telefono.

## Nuova apertura del 18 ottobre 2026

L'immagine dell'apertura è ora `month.webp`: il pannello «Bilancio mensile»
di `store-1-mese.png` (box 144, 401, 936, 1790; 792 × 1389, 73.468 byte,
WebP lossless). Il comando del README rigenera tutti e quattro i ritagli
con byte identici a quelli pubblicati, e gli hash RGB coincidono con il
manifesto. Il ritaglio finisce nella fascia bianca sotto «Fisse /
Variabili», così nessuna riga di testo resta tagliata.

`tests/browser.cjs`: **12 combinazioni superate**. `check_site.py` e
`play_links.py` superati. CSS: **8.841 byte**.

Screenshot del primo schermo guardati a 390 × 844, 768 × 1024 e
1440 × 900, IT ed EN, chiaro e scuro. A 1440 × 900 il telefono e la
didascalia stanno nel primo schermo (fine dell'apertura a 849 px).

Su telefono (fino a 700 px) Antonio ha trovato l'apertura pessima: un muro
di testo e un telefono piccolo e illeggibile in fondo. Ora il telefono è
largo quasi quanto lo schermo e si interrompe sul bordo della sezione
successiva, la descrizione è nascosta perché la schermata subito sotto dice
la stessa cosa, la didascalia non c'è, «Controlla tu» è un link normale
nella frase e nessuna parola resta sola sotto il pulsante. A 360 × 800 il
telefono comincia a 430 px e l'apertura finisce a 693 px (EN 472 e 735);
a 390 × 844 finisce a 706 px. Desktop e 768 px: screenshot identici al
pixel a prima della modifica.
Nessuno scorrimento orizzontale. Gli angoli del pannello del poster non
si vedono: li taglia il `border-radius`.

Limiti: la schermata è in italiano anche nella pagina inglese, ed è la
versione chiara anche in tema scuro, perché altre schermate non ci sono.

## Rifacimento del 18 ottobre 2026

Quattro modifiche: prove sulla privacy più corte, «Cosa fa» ridotto a tre
schermate (spese, obiettivi, importazione CSV; l'anno passa nella riga «E
poi» e `year.webp` esce dal sito e da `crops.json`), guardia contro i
segnaposto visibili in `check_site.py`, scala di token per spaziature,
testi e raggi nel CSS. L'immagine dell'apertura è invariata: nessuno
screenshot nuovo del mese in `originals/`.

`tests/browser.cjs`: **12 combinazioni superate** (IT/EN, 320, 390 e
1440 px, chiaro e scuro), zero violazioni axe. `scripts/check_site.py site`
e `scripts/play_links.py` superati.

La nuova regola di `check_site.py` è stata provata rompendola: «da
aggiungere» visibile nell'HTML italiano e «TODO» in quello inglese fanno
fallire la guardia; la stessa frase dentro un commento HTML e una parola
come «metodo» passano. Le pagine di `049a4ea`, prima che la PR #4
togliesse i segnaposto, vengono respinte su «da aggiungere», «to be added»
e «[ANTONIO’S WORDS». Il sito attuale passa.

Misure a 390 × 844 con cache vuota, server Python senza compressione,
byte ricevuti contati con `Network.loadingFinished` di Chromium (metodo
diverso dalla sezione del 17 ottobre: confronta solo le colonne di questa
tabella fra loro). «Prima» è `main` a `d86860c`.

| Misura | IT prima | IT dopo | EN prima | EN dopo |
| --- | ---: | ---: | ---: | ---: |
| Prima schermata | 105.585 B | 130.028 B | 105.847 B | 130.316 B |
| Pagina intera | 206.957 B | 186.794 B | 207.219 B | 187.082 B |
| Altezza pagina | 6.651 px | 6.066 px | 6.857 px | 6.327 px |
| Testo delle prove | 863 car. | 718 car. | 845 car. | 715 car. |
| Fondo dell'apertura | 492 px | 492 px | — | 534 px |

La prima schermata pesa di più perché la pagina più corta porta
`movements.webp` dentro la soglia del caricamento lazy di Chromium;
la pagina intera pesa meno perché `year.webp` non c'è più. L'obiettivo
di 5.500 px di altezza non è raggiunto. CSS: **8.553 byte**, entro
12.000.

Guardati gli screenshot a pagina intera a 320, 390, 768 e 1440 px, IT ed
EN, chiaro e scuro. Nessun testo tagliato, nessuno scorrimento
orizzontale, le tre funzioni alternano testo e immagine da 768 px in su e
si impilano sotto. Rispetto a prima della scala di token: testo piccolo
da 14 a 13 px, pulsante da 17 a 16 px, nome in testata da 24 a 21 px,
padding delle sezioni su telefono da 44 a 48 px; impaginazione uguale.
Su telefono la riga di «Controlla tu» / «Check for yourself» è più alta
delle altre perché il link ha un'area di tocco di 44 px: c'era già prima.

Non verificati: sito pubblicato, scheda Play, badge ufficiali, forma UTM
letta da Play Console (rete bloccata o dati non disponibili).

## Rifinitura del 17 ottobre 2026

La richiesta successiva del titolare aggiunge carattere e transizioni alla
base statica del 16 ottobre. Cambia solo il CSS del sito; HTML, testi,
immagini e font restano gli stessi. DM Sans ha pesi più decisi e un accento
in corsivo; fondale lavanda inclinato, feature alternate su desktop e
invito finale su una superficie dedicata danno ritmo alla pagina.

La suite `tests/browser.cjs` è stata eseguita sulla revisione: **12
combinazioni superate**, IT/EN a 320, 390 e 1440 px in chiaro/scuro,
zero violazioni axe WCAG 2 A/AA e 2.1 AA, nessun overflow o immagine
mancante, link Play corretti e nessuno script della pagina.

Un controllo browser separato ha esercitato IT/EN a 390 e 1440 px, con
movimento normale e ridotto, per **8 combinazioni**. Con movimento
normale, ingresso dell'apertura da 650 ms e transizioni hover da 220 ms.
Le funzioni seguono una timeline di scorrimento: misurati circa 13 px
all'ingresso e 0 px quando entrano completamente nella vista. Un salto
istantaneo alla terza funzione mantiene opacità 1 e visibilità normale
su tutte le funzioni. Nessuna dissolvenza nasconde testi o schermate.
Con movimento ridotto: zero animazioni, durata delle transizioni 0 s,
scorrimento automatico ordinario e nessuna trasformazione delle funzioni.
Il supporto alle timeline è stato rilevato in Chromium; nei browser che
non le supportano la regola `@supports` lascia le funzioni statiche.
Non è stata dichiarata una prova in altri motori browser.

Il 19 ottobre 2026 si sono aggiunti tre ritocchi leggeri, solo CSS e tutti
dentro `prefers-reduced-motion: no-preference`: il secondo telefono
dell'apertura entra da destra con dissolvenza (800 ms, ritardo 400 ms, a fine
corsa opacità 1), titoli e voci delle sezioni salgono di 1 rem entrando nella
vista (stessa regola `@supports` delle funzioni, senza dissolvenza) e il cambio
di tema passa da una transizione di 300 ms su colori e bordi. Il test del
browser usa movimento ridotto per misurare colori stabili.

Ispezionate aperture e funzioni desktop nei due temi, feature a 768 px,
telefono italiano e inglese, con attesa del caricamento lazy delle immagini.
Rilevati e ricontrollati i rettangoli a 320, 390, 768 e 1440 px in entrambe
le lingue e i temi: nessun overflow o target sotto 44 × 44 px. L'apertura
italiana termina ancora a 703 px e quella inglese a 745 px nel viewport
390 × 844. Il titolo desktop italiano resta su due righe a 62 px.
Le anteprime statiche finali sono in `anteprime-20261017/` e non vengono
pubblicate nella cartella `site/`.

Misura finale a 390 × 844 con cache iniziale vuota, server Python senza
compressione e `transferSize`, con lo stesso metodo descritto sotto:

| Pagina | Prima schermata | Pagina intera |
| --- | ---: | ---: |
| Italiano | 106.349 byte | 208.161 byte |
| Inglese | 106.727 byte | 208.539 byte |

CSS: **7.997 byte**, entro 8.000. Nessuna richiesta esterna. Guardia di
pubblicazione, verifica dei link Play e `git diff --check` superati.
Nessun file immagine dell'app modificato. Restano i segnaposto documentati
per frase personale, badge e autorizzazioni Play; questa rifinitura non
li sostituisce con contenuti inventati.

## Baseline verificata il 16 ottobre 2026

Controlli eseguiti il **16 ottobre 2026**, sul branch dedicato alla pagina
IT/EN. Server Python sulla porta 8000 al percorso `/Bada-ai-tuoi-soldi/`.
Non è una verifica della pagina pubblicata: questa revisione non viene
unita a `main` né pubblicata durante la consegna.

## Browser e accessibilità

Suite `tests/browser.cjs` eseguita con Playwright 1.56.1,
`@axe-core/playwright` 4.10.2 e Chromium `/usr/bin/chromium`:

```sh
NODE_PATH=/tmp/bada-tools/node_modules CHROMIUM_PATH=/usr/bin/chromium node tests/browser.cjs
```

**12 combinazioni superate:** italiano e inglese, larghezze 320, 390 e
1440 px, tema chiaro e scuro. Per ogni combinazione: nessuno scorrimento
orizzontale, immagini caricate anche dopo lo scorrimento, un solo H1,
parametri UTM presenti su tutti i link Play, nessun elemento o richiesta
script della pagina, zero violazioni axe WCAG 2 A/AA e 2.1 AA.

Il percorso `/opt/pw-browsers/chromium` indicato nel brief non esiste in
questa macchina. È stato usato il browser già installato, senza eseguire
`playwright install`. Un primo avvio del test aveva incontrato un server
con processo vivo ma risposta vuota: il server avviato durante questa
attività è stato riavviato con log su file, quindi controllato con HTTP.
Il test axe usa contesti browser espliciti, necessari al suo audit.

Il controllo automatico non sostituisce una verifica con lettore di
schermo. Le FAQ sono tre articoli sempre leggibili; il solo `details`
espandibile è la spiegazione dei permessi.

## Ispezione visiva e apertura

Guardate le pagine italiane complete a **320, 390, 768 e 1440 px in
entrambi i temi**, oltre alle aperture a 390 e 768 px in chiaro.
Guardate anche le aperture inglesi a 390 px in chiaro e 1440 px in scuro.

- A 320 px la testata resta su una riga; titolo, collegamenti e testo
  rientrano nel contenitore. Le funzioni si susseguono verticalmente,
  senza caroselli; le immagini mantengono la scheda intera del ritaglio.
- A 390 px titolo e descrizione precedono un solo ritaglio del disponibile.
  L'ultimo elemento dell'apertura, la didascalia, termina a **703 px in
  italiano** e **745 px in inglese**, entro gli 844 px richiesti.
- A 768 px testo e scheda iniziale sono affiancati, con titolo italiano su
  tre righe; le quattro funzioni restano blocchi distinti uno sotto l'altro.
- A 1440 px i titoli e le prove hanno colonne distinte; i ritagli delle
  funzioni arrivano a 400 px di larghezza, senza telefoni decorativi.
  In scuro le superfici sono grafite e i link lavanda; le schermate
  conservano il tema chiaro fornito, senza filtri.
- I segnaposto dei badge e della frase personale sono riconoscibili:
  non sono contenuti finali approvati dall'autore.

La misurazione dei rettangoli di tutti i link e del `summary` a queste
quattro larghezze, in entrambi i temi e in entrambe le lingue, non ha
trovato target sotto 44 × 44 px. Lo zoom delle immagini è affidato al
browser tramite collegamenti al file WebP, senza visualizzatore personalizzato.

## Contrasto misurato

Rapporti calcolati con luminanza relativa sRGB:

| Testo | Sfondo | Contrasto |
| --- | --- | ---: |
| `#5b3fd6` | `#ffffff` | 6,716:1 |
| `#5b3fd6` | `#f5f5f7` | 6,168:1 |
| `#b8a6ff` | `#16151b` | 8,587:1 |
| `#b8a6ff` | `#1e1c25` | 7,962:1 |
| `#595563` | `#edecf2` | 6,157:1 |
| `#bdb8cb` | `#25222f` | 8,070:1 |

Tutti superano AA per testo normale. `#9071f4` è usato soltanto per il
bordo decorativo nell'apertura, non per testo o link.

## Peso reale nel browser

Misura a **390 × 844**, nuovo contesto browser per ogni lingua, cache
iniziale vuota, server Python senza compressione. Alla prima schermata
si attende il caricamento e l'inattività della rete; poi si scorrono tutte
le immagini lazy e si misura di nuovo. Valori ottenuti sommando
`transferSize` di Navigation Timing e Resource Timing, quindi comprensivi
dell'overhead HTTP riportato dal browser. La seconda consultazione
dell'icona come favicon è servita dalla memoria, con trasferimento zero,
e non viene contata due volte. KB decimali.

| Pagina | Prima schermata | Pagina intera |
| --- | ---: | ---: |
| Italiano | 106.339 byte (106,3 KB) | 208.151 byte (208,2 KB) |
| Inglese | 106.717 byte (106,7 KB) | 208.529 byte (208,5 KB) |

Nessuna richiesta a servizi esterni in queste visite. La feature graphic
è referenziata nei metadati social e non è scaricata dalla normale visita
del browser: un crawler social può richiederla separatamente. I badge
ufficiali non sono ancora inclusi; dopo averli aggiunti va ripetuta la
misura. Il CSS pesa **7.987 byte**, sotto il limite di 8.000.

## Asset, collegamenti e guardia

- Sei poster spostati in `originals/` senza modificare i byte. Cinque
  WebP lossless: **121.470 byte complessivi**, con pixel RGB decodificati
  identici ai rispettivi ritagli dei PNG. Coordinate e hash nel manifesto
  `originals/crops.json`; nessun ridimensionamento delle schermate.
- L'icona 192 × 192, invariata da `main`, coincide con l'icona ufficiale
  1024 × 1024 ridimensionata LANCZOS. Feature graphic e licenza del font
  conservate. Nessuna immagine dell'app ricostruita.
- `python3 scripts/play_links.py` superato: quattro link corrispondenti
  all'unico formato UTM di manutenzione.
- `python3 scripts/check_site.py site` superato. La guardia è eseguita
  anche dal workflow Pages prima della configurazione e dell'upload.
- Guardia rotta deliberatamente su fixture temporanee: file `.JS`,
  `<ScRiPt` nell'HTML, script in SVG, file di 100.001 byte e falsa
  eccezione `feature-graphic.png` fuori da `assets/` respinti. Fixture
  valida e immagine binaria contenente la sequenza `<script` accettate:
  la guardia non interpreta i PNG come testo. Il sito effettivo non è
  stato pubblicato con questi difetti.
- Formattazione HTML/JS/workflow e `git diff --check` superati. I due
  HTML condividono un solo CSS; sitemap contiene le due pagine.

## Limiti e punti aperti

Google Play, `github.io` e le pagine ufficiali dei badge Google sono
bloccati dalla rete dell'ambiente con HTTP 403. Non sono dichiarati
verificati sito pubblico, scheda store, informative pubbliche o pacchetto
Android distribuito. La verifica delle funzioni usa i sorgenti 1.2.1,
distinti da HEAD 1.2.2, come documentato in `SOURCES.md`.

Restano la frase personale di Antonio, gli SVG ufficiali dei badge,
la trascrizione delle voci di rete della scheda Play e il controllo della
forma UTM in Play Console. Nessun report Exodus disponibile: la relativa
affermazione è omessa. L'apertura usa ancora lo screenshot del mese
fornito: il nuovo screenshot dopo la correzione dell'app non è arrivato.
L'API GitHub è anch'essa bloccata; l'esito della creazione della pull
request va riportato separatamente dal salvataggio del branch.

## Aggiornamento del 28 novembre 2026 (app 1.3.0)

Aggiunte due voci alla lista «E poi» delle due pagine (il widget per la schermata Home e la
data scelta da un calendario) e aggiornate le date di `sitemap.xml`; nessuna modifica a
grafica, immagini o CSS. Le funzioni citate vengono dal `CHANGELOG` e dalle prove su
emulatore del ramo `release/1.3.0` del repository dell'app, non dalla scheda Play.

Eseguiti: `python3 scripts/check_site.py site` (nessun `.js`, nessun `<script`, nessun
segnaposto, nessun file oltre 100 KB) e `python3 scripts/play_links.py` (collegamenti Play nel
formato condiviso), più `git diff --check`. NON eseguita la suite Playwright/axe di
`tests/browser.cjs`: l'aggiunta sono due `<li>` dentro una lista esistente, ma non è stata
verificata nel browser a 320, 390 e 1440 px.

Unita il 29 novembre 2026 su richiesta del titolare, prima che la 1.3.0 sia su Google Play:
finché non esce, le due voci descrivono funzioni che la 1.2.2 non ha.

## Aggiornamento del 29 novembre 2026 (esempi del widget)

Nuova sezione «Sulla schermata Home» / «On your Home screen» nelle due pagine, con i tre widget (piccolo,
medio, grande) in tema chiaro e scuro, e due regole in `styles.css` (11.753 byte, sotto il limite di
12.000). Dodici immagini WebP nuove, la più grande di 21,3 KB. Le immagini sono ritagli di scatti dell'app
1.3.0 su emulatore Android 14 con i dati di `originals/app-2026-10-19/seed.cjs`: il disponibile reale del
widget (346,43 €) coincide con quello della schermata Mese già sul sito. Come sono state fatte:
`originals/widget-2026-11-29/LEGGIMI.md`.

Eseguiti: `python3 scripts/check_site.py site`, `python3 scripts/play_links.py`, `git diff --check`; ogni
riferimento a file (`src`/`href`) delle due pagine esiste (54 controllati: all'inizio la pagina inglese
puntava a `assets/` invece che a `../assets/`, trovato con l'anteprima e corretto); anteprima in Firefox
headless a 390 e 1440 px, in chiaro e in scuro, e aperta in Zen Browser.

NON eseguita la suite Playwright/axe di `tests/browser.cjs`: sul computer di lavoro non c'è Chromium (solo
Firefox), e la suite parte da `chromium.launch`. Le immagini nuove hanno testo alternativo che descrive le
cifre (una per tema, l'altra nascosta dalle classi `is-light`/`is-dark` come per le altre schermate), ma il
contrasto e l'ordine di lettura non sono stati misurati con axe.

Correzione dello stesso giorno: nelle prime versioni delle immagini il bordo del widget spariva lungo la curva
degli angoli (segnalato dal titolare, visto ingrandendo i pixel). Le immagini sono state rifatte ridisegnando
il bordo con la geometria vera del widget; controllati a occhio gli angoli ingranditi, chiari e scuri.

Allineamento (visto dal titolare in uno screenshot): le tre schede condividono tre righe con una sottogriglia
(immagine, titolo, testo), e i widget poggiano sulla stessa linea, quindi i titoli stanno alla stessa altezza
anche se il widget grande e' piu' alto. `styles.css` ora e' di 11.870 byte, sempre sotto i 12.000. Controllato
a 1366 px in scuro e a 390 px in chiaro (senza `loading="lazy"` nell'anteprima, per l'intermittenza dello
strumento).

Ritocchi del 30 novembre (richiesti dal titolare guardando la pagina): widget, titoli e testi della sezione
«Il disponibile» centrati nella loro colonna (solo `.widgets`, le altre sezioni non cambiano); meno spazio tra
«Cosa fa, in tre schermate» e la sezione widget, perche' due sezioni di fila con lo stesso sfondo sommavano i
due margini (da circa 185 a circa 90 px a 1306 px e a 390 px); la frase sulla scorciatoia dice «Aggiungi spesa»
dal menu dell'icona dell'app, sulla home o nella lista delle applicazioni, senza il gesto, perche' un tocco
semplice sull'icona apre l'app e il menu compare con la pressione prolungata (scorciatoia statica, dalla 1.2.0).
`styles.css` e' di 11.962 byte, sotto i 12.000. Non risolto: a circa 900 px la scheda «Grande» va a capo da
sola. Non eseguiti Playwright e axe (niente Chromium sul computer).

## 27 dicembre 2026: sito rifatto per la 2.0

- `python3 scripts/check_site.py site` e `python3 scripts/play_links.py` (ora tre link per pagina): passati. CSS 8.694 byte.
- `tests/browser.cjs` (Chrome 159), aggiornato al nuovo impaginato: passati i 12 casi (it/en, 320, 390, 1440 px, chiaro e scuro).
- Pagine guardate a 320, 390, 768, 1440 px in italiano e a 390 e 1440 px (scuro) in inglese; nessun errore in console né risorse mancanti.
- Cliccati in italiano (390 px) e inglese (1440 px): salto al contenuto, tutti i `<details>`, cambio lingua, logo. Interruttore del tema provato dal test. Indirizzi dell’informativa: 200.
- Frasi sui permessi confrontate con l’APK di produzione: nessun permesso Internet né SMS.
- Non provato: il sito pubblicato, un telefono vero, lettori di schermo, l’apertura effettiva dei link a Google Play e `mailto:`.

## 28 dicembre 2026: ritocchi SEO (solo in locale)

- Titoli e descrizioni accorciati, anteprima `og-image.jpg` 1200 × 630, precaricamento della prima schermata, dati strutturati `MobileApplication` come `itemprop`.
- `python3 scripts/check_site.py site` e `python3 scripts/play_links.py`: passati. SEOmator sulla copia locale legge i dati strutturati; le segnalazioni su canonical e hreflang dipendono dall’indirizzo locale.
- Non eseguito `tests/browser.cjs` (manca Chromium) e pagine non guardate in un browser.
