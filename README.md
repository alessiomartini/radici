# Radici

Metodo e sito per ripassare e consolidare ciò che ho studiato (fisica teorica e matematica, poi altri ambiti) e imparare cose nuove.
Pensato per il PC, alla scrivania.

Sito: https://alessiomartini.github.io/radici/ (GitHub Pages, statico, nessun build).

## In locale

```powershell
python -m http.server 8770
```

Poi apri http://localhost:8770. Controllo del contenuto: `python check.py` (YAML valido, id unici, prerequisiti esistenti, traduzioni allineate all'italiano).

## Come funziona

Una sessione al giorno, 20–30 minuti:

1. **Carte piccole** (definizioni, proposizioni, formule, esercizi brevi): quelle in scadenza più al massimo 5 nuove.
2. **Una carta grande** (teorema o derivazione), a carta e penna, poi confronto con una o più soluzioni.

Dopo ogni carta dai un voto (1 Di nuovo, 2 Difficile, 3 Bene, 4 Facile; tastiera: spazio e 1–4). Il voto va a
[FSRS](https://github.com/open-spaced-repetition/ts-fsrs) (lo scheduler di Anki, versione JS `ts-fsrs` da CDN), che decide quando rivederla.
**Salta domanda** (tasto S) toglie la carta dalla sessione di oggi senza voto: torna domani.
Le carte nuove arrivano solo quando i loro prerequisiti sono già stati visti, partendo dai campi di cui hai visto meno.
Nessuna carta torna due volte nella stessa sessione: anche "Di nuovo" la ripropone domani.

Perché così (evidenza): retrieval practice e ripetizione spaziata sono le tecniche più efficaci nella review di
Dunlosky et al. 2013; sessioni brevi e distribuite battono quelle lunghe (Cepeda et al. 2006); mescolare i campi
aiuta soprattutto in matematica (Brunmair & Richter 2019).

## Dati

- `content/<lingua>/*.yaml`: le carte, una lista per campo. L'italiano (`content/it/`) è la fonte di verità; un file nuovo va aggiunto
  anche a `CONTENT` in `app.js` (e si alza `VERSION` quando cambia il contenuto).
- Lingue: italiano e inglese (selettore in alto, salvato in `localStorage` `radici-lang`; di default la lingua del browser, altrimenti inglese).
  I progressi sono legati all'id, quindi valgono in tutte le lingue. **Aggiungere una lingua** (es. spagnolo): copiare `content/it/`
  in `content/es/` e tradurre i testi (id, ordine, `kind`, `prereq` e matematica restano identici), poi aggiungere un blocco `es` al
  dizionario `T` in `app.js`. `python check.py` segnala ogni differenza di struttura o di formule.
- Progressi (stato FSRS di ogni carta + log di ogni voto): in `localStorage` del browser, chiave `radici-state`. Restano solo su quel
  browser: **Esporta** scarica un backup JSON, **Importa** lo ripristina. Se l'ultimo backup ha più di 7 giorni, la barra in alto lo dice.

Come si scrive una carta (contenuto, aspetto, figure): `docs/scrivere-carte.md`.

### Schema di una carta

```yaml
- id: cm-el                 # stabile per sempre: lo storico è legato all'id
  field: Meccanica classica
  kind: derivazione         # definizione | proposizione | formula | teorema | derivazione | esercizio (in italiano in tutte le lingue)
  title: Equazioni di Eulero-Lagrange
  prereq: [cm-azione]       # id che devono essere già visti
  prompt: Deriva ...        # testo con matematica $...$ / $$...$$ (KaTeX)
  answer: ...
  solutions:                # una o più vie, anche da campi diversi
    - label: Variazione dell'azione
      steps: |
        ...
      uses:                 # risultati importanti presi da un altro campo
        - field: Analisi
          result: Lemma fondamentale del calcolo delle variazioni
  figure: didascalia        # facoltativo: figura accanto alla domanda, img/<id>.svg (figure_answer: nella risposta, img/<id>-r.svg)
  structures: ...           # facoltativo: quali strutture matematiche servono e come si usano
  applications: ...         # facoltativo: a cosa serve in pratica
  source: ...               # facoltativo: da dove viene (es. Schuller, Mechanik, cap. 18)
  connections:              # ponti verso altri campi
    - field: QFT
      note: ...
```

Feedback: il bottone in basso a destra manda le note al Worker `site-notes` (sito `radici`).
