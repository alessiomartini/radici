# Come si scrive una carta

Schema dei campi in `README.md`. Modello di stile e di profondità: `content/it/geometria-differenziale.yaml` e, per gli esercizi,
`cm-ex-*` in `content/it/meccanica-classica.yaml`. Alessio ha approvato questo formato (2026-12-22).

## Contenuto
- **Correttezza prima di tutto.** Ogni formula si ricontrolla: con sympy o numpy quando si può (segni, fattori 2, limiti), altrimenti
  rifacendo il passaggio. Ciò che non si riesce a confermare si toglie. Convenzioni (segni, segnatura, Fourier, $\hbar=1$?) scritte sulla carta.
- La domanda fa **recuperare o derivare**, non riconoscere: "spiega", "deriva", "disegna", "calcola". Mai una domanda da sì/no senza perché.
- La risposta è completa in poche righe; i passaggi stanno in `solutions`. Per teoremi e derivazioni, più soluzioni da campi diversi quando esistono.
- `structures` (carte di teoria matematica): quali strutture servono, quali no, e cosa cambia se si toglie un'ipotesi.
- `applications` (tutte le carte): a cosa serve davvero, con casi concreti e la ricetta d'uso, non un elenco di campi.
- Circa un terzo di `kind: esercizio`: un conto concreto fino al risultato, con un **controllo** (limite, unità, simmetria).
- `connections`: ponti veri verso altri campi, con la formula o l'idea che li fa. Citare le carte esistenti come "carta cm-poisson".
- `prereq`: solo id esistenti (anche di altri file), pochi e necessari. Nel file, l'ordine va dal semplice al complesso.
- `source`: libro o capitolo di Schuller davvero consultato o di riferimento standard. Mai inventare citazioni o numeri.
- Kind: definizione, proposizione, formula, teorema, derivazione, esercizio. Teoremi e derivazioni sono le sessioni lunghe (una al giorno).

## Aspetto
- La domanda deve respirare: una frase di contesto, poi la formula importante in `$$...$$` **su una riga sua**, poi la richiesta.
- Più richieste = elenco numerato (`1. `, `2. ` a inizio riga). Righe vuote fra i blocchi (danno i paragrafi).
- Niente formule lunghe dentro una frase. `$$...$$` sta tutto su una riga del YAML e non si spezza.
- Lo stesso vale per risposte e soluzioni: un'idea per paragrafo, **grassetto** solo per i termini chiave.
- Nella matematica niente `%` e niente comandi non supportati da KaTeX.

## Figure
- Solo se aiutano a capire (geometria, grafici, contorni, diagrammi): circa una carta su quattro.
- `figure: didascalia` la mostra nella domanda e legge `img/<id>.svg`; `figure_answer: didascalia` nella risposta e legge `img/<id>-r.svg`.
  Se la figura svela la risposta, va in `figure_answer`.
- Si generano con uno script per campo, `tools/figure_<campo>.py`, che usa `tools/fig.py` (stile, colori, regole). Dopo averle generate, guardarle.

## Lingue
- L'italiano si scrive per primo; poi l'inglese con gli stessi id, struttura e formule, nello stesso commit.
- Parole dentro la matematica solo in `\text{...}` (si traducono). Virgola decimale `{,}` in italiano, punto in inglese.
- Nomi dei campi in inglese: quelli già usati in `content/en/`. Ortografia americana.
- Italiano semplice e diretto: niente calchi dall'inglese, niente trattini lunghi.
