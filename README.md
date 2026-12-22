# Text Humanizer

Riscrive un testo come l'avrebbe scritto la persona che lo firma, in qualsiasi lingua, tenendo i fatti e senza aggiungerne. Slogan, massime e frasi di circostanza se ne vanno di proposito. Su richiesta si limita a renderlo più chiaro o a correggerne gli errori.

Serve a chi leggerà il testo, non a superare i rilevatori di testi generati.

## Uso

Chiedi con parole tue e incolla il testo, oppure indica un file.

| Che cosa chiedi | Che cosa fa |
|---|---|
| "Umanizza", "rendilo naturale", "sembra scritto da ChatGPT" | Elenca tutto ciò che deve restare, racconta il testo da capo partendo da quell'elenco e lo confronta con l'originale |
| "Rendilo più scorrevole", "più chiaro" | Ripara le frasi che ne hanno bisogno, nell'ordine in cui stanno |
| "Correggi solo gli errori" | Corregge ortografia, grammatica e punteggiatura, e nient'altro |

Prima arriva il testo completo, poi al massimo tre righe: che cosa è cambiato di proposito e che cosa puoi controllare solo tu. Codice, comandi, percorsi, link, segnaposto, dati nelle tabelle, testi legali, nomi di prodotto e citazioni restano come sono.

Con un file vedi il risultato e scegli: sovrascriverlo, salvarlo accanto all'originale come `<nome>.humanized.<ext>` o non scrivere nulla.

Se alleghi un esempio di come scrivi, il testo prende la tua voce.

## Installazione

**Mukade:** Sync, **Add plugin**, `https://github.com/acaprino/text-humanizer` (oppure scegli `text-humanizer.mp` sul tuo computer).

**Claude Code**

```sh
claude plugin marketplace add acaprino/text-humanizer
claude plugin install text-humanizer@text-humanizer
```

**Codex**

```sh
codex plugin marketplace add acaprino/text-humanizer
codex plugin add text-humanizer@text-humanizer
```

**Gemini CLI**, con il comando `/text-humanizer:humanize`

```sh
gemini extensions install https://github.com/acaprino/text-humanizer
```

**Antigravity**

```sh
agy plugin install <percorso-del-repo>/text-humanizer/adapters/antigravity
```

**OpenCode, Pi, Hermes, DeepSeek e VS Code Copilot:** segui `text-humanizer/adapters/<host>/INSTALL.md`.

La skill è un file solo, quindi funziona anche copiando `skills/text-humanizer/` nella cartella delle skill del tuo agente.

## Come è fatto

Il metodo è una pagina, [`skills/text-humanizer/SKILL.md`](skills/text-humanizer/SKILL.md). Il resto serve a distribuirla:

- `text-humanizer.mp` è il progetto [Mukade](https://github.com/acaprino/mukade), da cui nasce il pacchetto per ogni host.
- `text-humanizer/`, i due `marketplace.json` e `releases/` sono generati a ogni rilascio. Non si modificano a mano.
- `gemini-extension.json` e `commands/` servono a Gemini CLI, che legge direttamente `skills/`.

## Modificare e rilasciare

1. Modifica `skills/text-humanizer/SKILL.md`, fai il commit e il push.
2. In Mukade apri `text-humanizer.mp`, sposta la fonte su quel commit e riporta lo stesso testo nella capability `text-humanize`. I test controllano che i due testi coincidano.
3. Porta `text-humanizer.mp` su `main` senza squash, così il commit della fonte resta raggiungibile. Il [workflow di rilascio](.github/workflows/release.yml) verifica il progetto, esegue i test, rigenera i file dello store e pubblica la release.

Per i test locali:

```sh
python -m pytest -q tests
```

## Licenza

MIT, vedi [`LICENSE`](LICENSE).
