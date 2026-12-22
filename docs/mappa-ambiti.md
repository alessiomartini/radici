# Mappa degli ambiti

Cosa deve contenere Radici, campo per campo, e in che ordine. Fonti dell'elenco: i corsi della sezione Education del sito
personale, i quattro corsi di Frederic Schuller (appunti nei repo `lecture-notes-schuller-*`), la lista di studio nel `ROADMAP.md`.
I numeri di carte sono stime. Un campo = un file `content/<lingua>/<campo>.yaml` = una PR.

**Regola per ogni campo**: definizioni e teoremi portanti (con `structures`), a cosa servono in pratica (`applications`),
e circa un terzo di esercizi (`kind: esercizio`) in cui lo strumento si usa fino al risultato.

Sigle: GA = Geometric Anatomy, GL = Gravity and Light, ME = Mechanik, QM = Quantum (TP-2 cap. 1-20, QT cap. 21-41).

## Fatti
| Campo | Carte | Schuller |
|---|---|---|
| Meccanica classica (+ Legendre in termodinamica e grandi deviazioni) | 30 | ME 13-21, GA 28 |
| Analisi complessa | 15 | - |
| Geometria differenziale | 19 | GA 4-12, 21-25; GL 1-12; ME 2-7 |

## Ordine proposto
| # | Campo | Carte | Contenuto portante | Strumenti da saper usare | Schuller |
|---|---|---|---|---|---|
| 2 | Algebra lineare e analisi funzionale | ~18 | duale e tensori, teorema spettrale, SVD, Hilbert, autoaggiunto contro simmetrico, spettro, Stone | diagonalizzare, SVD/PCA, domini di un operatore | QM 5-8, 22-32, GA 8 |
| 3 | Meccanica quantistica | ~20 | assiomi, misura, incertezza, spin, sistemi composti, oscillatore, idrogeno, potenziali periodici, stati misti | operatori di salita, Clebsch-Gordan, perturbazioni, bande | QM 1-4, 9-21, 33-41 |
| 4 | Probabilità e processi stocastici | ~18 | misura e integrale, LLN, CLT, condizionata, martingale, Markov, Itô, Fokker-Planck | stime di Chernoff, Itô, Monte Carlo, Bayes | QM 25-26 |
| 5 | Meccanica statistica | ~18 | insiemi, Ising, campo medio, correlazioni, gruppo di rinormalizzazione, fuori equilibrio, FDT, Jarzynski | funzioni di partizione, matrice di trasferimento, Langevin | - |
| 6 | Gruppi, algebre di Lie, rappresentazioni | ~16 | gruppi di Lie, esponenziale, SU(2)/SO(3), radici, Dynkin, Schur, Casimir | pesi, prodotti tensoriali, regole di selezione | GA 13-18, QM 14-16 |
| 7 | Elettromagnetismo e relatività ristretta | ~15 | Maxwell con le forme, gauge, multipoli, onde, radiazione, covarianza | espansione in multipoli, guide d'onda, trasformazioni di Lorentz | ME 22-23, GL 14 |
| 8 | Equazioni differenziali e Fourier | ~15 | esistenza e unicità, Frobenius, Sturm-Liouville, funzioni di Green, onde/calore/Laplace, distribuzioni | separazione di variabili, serie di potenze, FFT | QM 38 |
| 9 | Relatività generale | ~18 | spaziotempo, principio di equivalenza, Einstein, Schwarzschild, cosmologia, onde gravitazionali, Penrose | orbite, redshift, Friedmann, lensing | GL 9, 13-28; ME 22-23 |
| 10 | Fibrati e teorie di gauge | ~15 | fibrati principali e associati, connessioni, curvatura, trasporto parallelo, spin, Yang-Mills | olonomia, Aharonov-Bohm, fase di Berry | GA 19-27 |
| 11 | QFT | ~20 | campo libero, Wick, Feynman, LSZ, rinormalizzazione, gauge, anomalie, simmetrie generalizzate | un loop, beta function, identità di Ward | GA 22, QM 41 |
| 12 | Topologia e topologia algebrica | ~14 | compattezza, connessione, gruppo fondamentale, rivestimenti, omologia, categorie | $\pi_1$ e omologia di spazi semplici, difetti topologici | GA 4-6, GL 1-2 |
| 13 | Materia condensata | ~14 | bande, fononi, seconda quantizzazione, BCS, Hall, ordine topologico, gauge su reticolo | tight binding, Bogoliubov, toric code | QM 20, 40 |
| 14 | Informazione, classica e quantistica | ~14 | entropia, KL, Shannon, canale, entanglement, codici | mutua informazione, Bell, correzione d'errore | QM 37 |
| 15 | Machine learning | ~16 | regressione, bias-varianza, SGD, backprop, transformer, generalizzazione | gradienti a mano, scelta del modello | - |
| 16 | Sistemi dinamici, caos, RMT, complessità | ~16 | stabilità, biforcazioni, Lyapunov, Koopman, semicerchio di Wigner, Marchenko-Pastur | linearizzare, DMD, pulire una matrice di covarianza | ME 20 |
| 17 | Finanza quantitativa ed econofisica | ~16 | no-arbitraggio, Black-Scholes, portafoglio, code pesanti, impatto di mercato | prezzare un'opzione, VaR, Kelly | - |
| 18 | Giochi, economia, moneta | ~12 | Nash, ESS, replicatore, bilanci bancari, gerarchia della moneta | giochi 2x2, leggere un bilancio | - |
| 19 | Logica e insiemi | ~8 | predicati, ZFC, cardinalità, scelta | dimostrazioni formali brevi | GA 1-3 |
| 20 | CFT e stringhe | ~14 | OPE, Virasoro, stati e operatori, corda bosonica, AdS/CFT | funzioni a 2-3 punti, spettro della corda | - |
| 21 | Argomenti di ricerca di Schuller | ~8 | sistemi port-Hamiltonian, gravità costruttiva, struttura causale da materia | modellare un circuito o un fluido per porte | ME 24-28, GL 26, 29-35 |

Totale stimato: circa 305 carte nuove. A 5 piccole e 1 grande al giorno sono circa tre mesi di carte nuove, più i ripassi:
conviene aggiungere i campi man mano, non tutti insieme.

## Carte ponte (da mettere nel secondo dei due campi)
- Wick ⇔ Isserlis (QFT, probabilità); QFT euclidea ⇔ meccanica statistica; Langevin ⇔ MSRJD
- Laplaciano: armoniche sferiche, oscillatore, equazione del calore, moto browniano
- Stokes: Gauss, Cauchy, cariche conservate, operatori topologici
- Curvatura: relatività generale, campo elettromagnetico, fase di Berry
