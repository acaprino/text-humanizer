# Text Humanizer

Rende naturale un testo in prosa, in qualsiasi lingua, senza inventare contenuti: niente fatti, numeri, nomi, date, citazioni o fonti che non siano già nel testo. Non serve a superare i rilevatori di testo generato: corregge i problemi di scrittura (vaghezza, enfasi, riempitivi, formule) che fanno sembrare un testo scritto da una macchina.

Questo repository è un **plugin store [Muro](https://github.com/acaprino/muro)**. L'unica sorgente è il file **[`text-humanizer.mp`](text-humanizer.mp)**, che contiene il pacchetto Muro, gli input fissati al commit `c4d8276`, i record, lo storico e la build per ogni host supportato. La cartella `text-humanizer/`, `.claude-plugin/marketplace.json`, `.agents/plugins/marketplace.json` e `releases/` sono generati dal file `.mp` a ogni rilascio.

## Installazione

### Claude Code

```sh
claude plugin marketplace add acaprino/text-humanizer
claude plugin install text-humanizer@text-humanizer
```

*(Da copia locale: `claude plugin marketplace add <percorso-del-repo>` + `claude plugin install text-humanizer@text-humanizer`, oppure per una sola sessione `claude --plugin-dir <percorso-del-repo>/text-humanizer/adapters/claude-code`.)*

### OpenAI Codex

```sh
codex plugin marketplace add acaprino/text-humanizer
codex plugin add text-humanizer@text-humanizer
```

### Gemini CLI

Usa `gemini-extension.json`, la skill `skills/text-humanizer/` e il comando `/text-humanizer:humanize`:

```sh
gemini extensions install https://github.com/acaprino/text-humanizer
```

*(Da copia locale: `gemini extensions link <percorso-del-repo>`. Per la sola skill senza comando slash: `gemini skills install https://github.com/acaprino/text-humanizer`.)*

### Antigravity (`agy`)

```sh
agy plugin install <percorso-del-repo>/text-humanizer/adapters/antigravity
```

### Muro Desktop e altri harness

- **Muro Desktop:** **Sync → Add plugin** → `https://github.com/acaprino/text-humanizer` (oppure seleziona `text-humanizer.mp` in locale).
- **OpenCode, Pi, Hermes, VS Code Copilot:** segui `text-humanizer/adapters/<harness>/INSTALL.md` oppure estrai l'adattatore da CLI:

```sh
muro project extract text-humanizer.mp --harness <harness> --out <cartella>
```

Se sullo stesso host avevi installato la vecchia skill standalone `humanize`, disattivala per evitare conflitti di routing.

## Uso

Chiedi direttamente in linguaggio naturale (o invoca `/text-humanizer` sugli host con comandi slash) passando un testo o il percorso di un file.

Si possono indicare:
- **Registro:** `docs`, `business`, `personal` (senza indicazione viene dedotto dal testo; nel dubbio vale `docs`, il più prudente).
- **Livello di intervento:** `proofread` (solo ortografia, accenti, concordanze e punteggiatura errata), `light` (ritocchi dentro ciascuna frase mantenendo ordine e struttura), `full` (riscrittura completa; invocare l'umanizzatore senza altro verbo vale `full`).
- **Voto di qualità:** su richiesta esplicita aggiunge la tabella di autovalutazione su cinque dimensioni (`/50`), subordinata al controllo di fedeltà.

Il risultato è un report nella lingua del testo: **Testo finale** completo (in un blocco di codice più lungo di qualunque blocco interno), **Modifiche** raggruppate per pattern e **Punti aperti** (affermazioni tagliate o lasciate generiche perché il testo non forniva il fatto, segnaposto non compilati, incoerenze). Con un file in ingresso, chiede sempre conferma esplicita fra sovrascrivere il file originale, scrivere `<nome>.humanized.<ext>` o mostrare solo il risultato; senza scelta esplicita non scrive nulla.

## Cosa contiene (`0.0.2`)

| Percorso / Componente | Ruolo |
|---|---|
| `text-humanizer.mp` | Progetto Muro sorgente (pacchetto, input al pin `c4d8276`, record, storico, build multi-host). |
| `text-humanizer/GUIDE.html` | Guida interattiva offline del catalogo e degli esempi di attivazione. |
| `text-humanizer/capabilities/text-humanize.md` | Capability `text-humanize` (`writing.humanize-prose`) con zero testo sempre attivo in sessione. |
| `text-humanizer/scripts/text-humanizer/` | Originali impacchettati: `skills/humanize/SKILL.source.md`, `agents/text-humanizer.md`, `rules.md` (25 pattern), `italiano.md` (profilo italiano) e `pattern-catalog.md`. |
| `text-humanizer/adapters/` | Adattatori nativi per `claude-code`, `codex`, `antigravity`, `opencode`, `pi`, `hermes` e `vscode-copilot`. |
| `gemini-extension.json`, `skills/text-humanizer/`, `commands/` | Estensione, skill e comando `/text-humanizer:humanize` pronti per Gemini CLI (riferimenti sincronizzati da `text-humanizer.mp`). |

## Modifica e rilascio

Non modificare a mano `text-humanizer/`, `.claude-plugin/marketplace.json`, `.agents/plugins/marketplace.json` o `releases/`: il rilascio successivo li rigenera da `text-humanizer.mp`.

Per aggiornare il progetto, aprilo in Muro, modificalo e rilascialo:

```sh
muro project release text-humanizer.mp
```

Il push di `text-humanizer.mp` su `main` avvia [`.github/workflows/release.yml`](.github/workflows/release.yml), che richiama `project-store.yml` di Muro: valida il pacchetto, verifica le fonti al commit fissato, esegue `tests/` sul progetto scompattato, rigenera lo store e pubblica la GitHub Release `text-humanizer-v<version>` con `.mp`, `.zip` e relativi `.sha256`.

## Test

Esegui i test locali del repository (libreria standard Python 3):

```sh
python -m unittest discover -s tests -v
```

Con il progetto scompattato e un checkout di Muro (come in GitHub Actions `project-store.yml`):

```sh
PYTHONPATH=$MURO python -m muro project unpack text-humanizer.mp --out <cartella>
MURO_ROOT=$MURO MURO_PROJECT=<cartella> python -m pytest -q tests
```

## Licenza

MIT, vedi [`LICENSE`](LICENSE). Gli avvisi e le licenze delle fonti assorbite sono in [`text-humanizer/NOTICE.md`](text-humanizer/NOTICE.md) e [`text-humanizer/LICENSES/`](text-humanizer/LICENSES/).

## Origine e fonti

Estratto dal plugin `text-humanizer` 1.0.0 di daodan, dove era composto da skill `anti-ai-writing-patterns`, agente `text-humanizer` e workflow `/daodan:humanize-text`.

### Repository

- [blader/humanizer](https://github.com/blader/humanizer) di Siqi Chen (MIT, Copyright (c) 2025 Siqi Chen; licenza inclusa negli input del pacchetto come `upstream-license.txt`). È l'origine del catalogo dei pattern, riconciliato con la v3.1.0, commit `8c307f367c91bd974002f10f2be2965d642c13df`, il 2026-10-23. La numerazione locale (25 pattern) differisce dai 26 dell'originale; le regole di fedeltà, di tipografia e di scrittura su file sono locali.
- [hypnosdesign/claude-skill-scrittura-italiana](https://github.com/hypnosdesign/claude-skill-scrittura-italiana) (CC-BY-SA-4.0). Ne vengono alcune idee, riscritte senza riprenderne il testo: i livelli di intervento, la verifica di fedeltà su cinque voci, la concretezza finta, alcune famiglie di tic italiani, l'eccezione per il testo informale e l'autonomia del testo pubblicabile.

### Riferimenti

- [Wikipedia: Signs of AI writing](https://en.wikipedia.org/w/index.php?title=Wikipedia:Signs_of_AI_writing&oldid=1377577399), revisione 1377577399 del 2026-09-30, a cura di WikiProject AI Cleanup. Il catalogo ne segue l'impianto.
- Angela Ferrari, [*La semplicità sintattica in prospettiva testuale. Riflessioni a partire dalla Guida alla redazione degli atti amministrativi*](https://accademiadellacrusca.it/it/contenuti/la-semplicit-sintattica-in-prospettiva-testuale-riflessioni-a-partire-dalla-guida-alla-redazione-deg/9234), Accademia della Crusca, 19 marzo 2021. Sostiene le indicazioni su sintassi, ordine delle parole, passivo e soggetto sottinteso. Riguarda la scrittura italiana, non il riconoscimento di testi generati.
- Le norme redazionali dell'Accademia della Crusca, per virgolette e punteggiatura.

### Studi citati

- D. Kobak, R. González-Márquez, E.-Á. Horvát, J. Lause, [*Delving into LLM-assisted writing in biomedical publications through excess vocabulary*](https://doi.org/10.1126/sciadv.adt3813), Science Advances 11(27), 2025. Citato per il lessico in eccesso e per come cambia fra i modelli del 2023-24 e quelli successivi (pattern 7).
- A. Reinhart e altri, *Do LLMs write like humans? Variation in grammatical and rhetorical styles*, PNAS, 2025. Citato per la frequenza delle proposizioni participiali (pattern 3).
- T. S. Juzek, [*AI-Associated Lexical Shifts Across 34 Languages: Cross-Lingual Convergence and Diachronic Uptake in News Writing*](https://arxiv.org/abs/2605.25358), preprint arXiv, 2026. Citato nel profilo italiano per i verbi di enfasi e il lessico dell'importanza.
- G. Antonelli, citato nel profilo italiano come «Antonelli, 2025» per antilingua, registro innalzato, parallelismi negativi, chiusure e calchi dall'inglese. Il plugin d'origine non ne riportava il titolo.

Nessuno di questi studi è stato riletto per questa versione: le citazioni sono quelle del plugin d'origine.
