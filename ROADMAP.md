# Roadmap

<!--
Unico file per il futuro e il passato del progetto, letto da Projects Overview
(https://alessiomartini.github.io/projects-overview/). Sezioni:
- "## <fase>": checkbox "- [ ]" / "- [x]", danno la percentuale di avanzamento
- "## Idee":- [ ] Mappa dei progressi (Alessio, /brief 2026-12-24): "fare la lista di tutti gli argomenti che sto studiando, ho studiato e voglio studiare, e fare un sistema in cui tengo traccia dei progressi, una barra progressi/voto per ogni argomento, raccomandazioni sull'ordine in cui affrontare le cose, su quando fare un refresh di un certo argomento per evitare di dimenticarmelo". Proposta di Claude: una vista di Radici, non un progetto nuovo: catalogo, prerequisiti e FSRS ci sono già; mancano lo stato per argomento (voglio / sto / ho studiato), la barra calcolata dai voti delle carte e la data del prossimo ripasso per argomento
 checkbox, mostrate a parte, NON contano nella percentuale
- "## Decisioni e cose provate": prosa (scartato/rimandato e perché, provato e annullato, limiti e bug noti);
  niente checkbox, così non conta. Documenti di progetto lunghi in docs/, con un link da qui
- "## Log":- 2026-12-26: idea "mappa dei progressi" per argomento (da google-tasks, /brief 24/12)
 diario, "- AAAA-MM-GG: testo", una riga per giorno, la più recente in alto
-->

## Pilota
- [x] FSRS nel browser (`ts-fsrs`), progressi in localStorage con Esporta/Importa e avviso di backup
- [x] Sito pubblico su GitHub Pages
- [x] Sessione giornaliera: carte piccole + una grande, prerequisiti, interleaving
- [x] Carte pilota: meccanica classica (10) e analisi complessa (9), con soluzioni multiple e connessioni
- [x] Catalogo, calendario degli ultimi 30 giorni, tema chiaro/scuro, feedback
- [x] Sito multilingua: italiano (fonte) e inglese, selettore di lingua, `check.py` controlla che le traduzioni restino allineate
- [ ] Traduzione in spagnolo (`content/es/` + blocco `es` in `app.js`)
- [ ] Tre settimane di uso quotidiano, poi rivedere limiti (5 nuove/giorno, 1 grande) e formato delle carte
- [x] Ampliare il pilota a ~15 carte per campo (meccanica: trasformazioni canoniche, corpo rigido, variabili azione-angolo; complessa: Laurent e singolarità, prolungamento analitico, mappe conformi)
- [x] Approfondimenti: o una spiegazione completa o un link (es. Wikipedia), mai a metà (nota dal sito, 2026-11-28, su `cm-hj`)
- [x] Dopo le domande di teoria/definizioni, brevi esercizi (`kind: esercizio`) per fissare i concetti (nota dal sito, 2026-11-28)
- [x] Nei temi matematici, dire esplicitamente (campo `structures`) quali strutture servono e come si usano (insieme, topologia, metrica, forma simplettica, fibrato vettoriale, connessione, G-struttura su fibrato principale...) (nota dal sito, 2026-11-26, su `ca-olomorfa`)
- [x] Sessione: mai la stessa carta due volte nella stessa sessione; almeno all'inizio preferire la varietà, fino ad averle viste tutte (oggi «Di nuovo» la ripropone a fine sessione) (nota dal sito, 2026-11-29)
- [x] `ca-cr`: controllare la soluzione 2, il passaggio a u_{z z̄} = 0 non sembra giustificato (nota dal sito, 2026-12-01)
- [x] Applicazioni pratiche (`applications`) su tutte le carte di teoria: a cosa serve lo strumento e come si usa
- [x] Aggiungere `structures` anche alle 19 carte del primo pilota
- [x] Pulsante "Salta domanda" (tasto S): niente voto, la carta torna domani
- [x] Impaginazione delle domande: formule su riga propria, elenchi numerati, figure SVG (`img/`, generate da `tools/figure_*.py`)

## Catalogo
- [x] Mappa di tutti gli ambiti con ordine, numero di carte e capitoli di Schuller: `docs/mappa-ambiti.md`
- [x] Geometria differenziale (19 carte, dai corsi di Schuller)
- [x] Algebra lineare e analisi funzionale (20 carte)
- [x] Meccanica quantistica (24 carte)
- [x] Probabilità e processi stocastici (24 carte)
- [x] Meccanica statistica (21 carte)
- [x] Gruppi, algebre di Lie, rappresentazioni (19 carte)
- [x] Elettromagnetismo e relatività ristretta (19 carte)
- [x] Equazioni differenziali e Fourier (17 carte)
- [x] Relatività generale (21 carte)
- [x] Fibrati e teorie di gauge (17 carte)
- [x] QFT (23 carte)
- [x] Topologia e topologia algebrica (16 carte)
- [x] Materia condensata (16 carte)
- [x] Informazione, classica e quantistica (19 carte)
- [x] Machine learning (18 carte)
- [x] Sistemi dinamici, caos, RMT, complessità (20 carte)
- [x] Finanza quantitativa ed econofisica (18 carte)
- [x] Giochi, economia, moneta (14 carte)
- [x] Logica e insiemi (11 carte)
- [x] CFT e stringhe (16 carte)
- [x] Argomenti di ricerca di Schuller (9 carte)
- [ ] Elenco dei fondamentali per ogni corso della sezione Education del sito personale (bachelor, master, seminari)
- [ ] Minimo del fisico teorico da più fonti: Theoretical Minimum di Landau, "How to become a good theoretical physicist" di 't Hooft, The Theoretical Minimum di Susskind, programmi di qualifying exam
- [ ] Teoremi portanti di ogni campo matematico (perché il campo esiste), con albero dei prerequisiti
- [ ] Argomenti nuovi dalla lista di studio: RMT, meccanica statistica fuori equilibrio e grandi deviazioni, informazione classica e quantistica, caos, complessità, teoria dei giochi / economia / finanza
- [ ] Carte ponte esplicite: Wick ⇔ Isserlis, QFT euclidea ⇔ meccanica statistica, Langevin ⇔ MSRJD
- [x] Elettromagnetismo: una domanda sull'espansione in multipoli (nota dal sito, 2026-11-28)
- [x] Equazioni differenziali: ripasso delle tecniche di soluzione, serie di potenze, teoria di (Sturm-)Liouville, ecc. (nota dal sito, 2026-11-28)

## Idee
- [ ] Vista "connessioni": grafo dei campi e dei ponti fra carte
- [ ] Carte "cosa si rompe se tolgo l'ipotesi X" generate per ogni teorema
- [ ] Ottimizzare i parametri FSRS sul mio storico dopo qualche centinaio di voti
- [ ] Modalità per ambiti nuovi (storia, economia...): prima esempi svolti, poi richiamo
- [ ] Import dei mazzi di `anki-decks` per avere tutto in un posto
- [x] Carte di teoria dei giochi (da Hotz, A Short Introduction to Game Theory, in Studio/economia): saper presentare, spiegare e derivare best response, equilibrio di Nash, giochi 2x2, ESS, equazione del replicatore, Falco-Colomba (nota di Alessio nel PDF, 2026-12-17)
- Domande dalle note del sito (2026-11-26/28), da usare per approfondimenti o carte nuove:
  - [x] `cm-ciclica`: la coordinata ciclica è Noether per una simmetria interna (nel target space)? Questi termini hanno senso anche in meccanica classica o solo in QFT? → carte: cm-noether-interna
  - [x] `cm-azione`: fuori da R^n serve una metrica nell'integrale (√−g)? Con base 1d forse no; collegare con varietà differenziabili e fibrati: L vive sul fibrato tangente (con metrica), H sul cotangente (con forma simplettica)? → carte: cm-azione-strutture
  - [x] `cm-el`: Eulero-Lagrange su una varietà generica con topologia non banale, e con L che dipende da derivate più alte di q → carte: cm-el-varieta, cm-ostrogradsky
  - [x] `cm-noether`: simmetrie spaziali; le trasformazioni agiscono sullo spazio delle funzioni o sulle coordinate? Particella vincolata sulla sfera: servono fibrati e almeno due carte? → carte: cm-noether-sfera
  - [x] `cm-legendre`: capire meglio la trasformata di Legendre: significato geometrico (curva definita dalle tangenti), Legendre-Fenchel per funzioni non convesse, termodinamica (U, H, F, G), grandi deviazioni; nella derivazione fatta mancava la dipendenza dal tempo → carte: cm-legendre-geometria, -fenchel, -termo, -gd, cm-ex-tempo
  - [x] `cm-poisson`: intuizione (non solo derivazione dalla forma simplettica) del perché {f, g} dà la variazione di f lungo il campo hamiltoniano di g; legame con algebre e gruppi di Lie, campi invarianti a sinistra? → carte: cm-poisson-flusso, cm-poisson-lie
  - [x] `ca-olomorfa`: C = R^2 con una struttura complessa in più? Olomorfa = differenziabile in modo compatibile con la struttura complessa? → carte: ca-struttura-complessa
  - [x] `ca-cerchio`: ricordare perché si può deformare liberamente il contorno di integrazione → carte: ca-deformazione
  - [x] `ca-cr`: evidenziare le semplificazioni della derivazione 2; ripasso dell'algebra di Virasoro (connessione apprezzata) → carte: ca-cr (soluzione 2), ca-witt
  - [x] `cm-liouville`: ripasso dei concetti di i_X ω (prodotto interno) e L_X (derivata di Lie); aggiungere applicazioni il più diverse possibile? Qual è una densità sullo spazio delle fasi che si conserva? (2026-11-29) → carte: cm-liouville-lie
  - [x] `cm-legendre`: la condizione ∂²L/∂q̇² > 0 significa termine cinetico positivo in L, motivato dalla stabilità (energia con un minimo)? La formulazione hamiltoniana è più fondamentale della lagrangiana, o L è solo più comoda per le simmetrie? (2026-12-01) → carte: cm-legendre-regolare

## Decisioni e cose provate
- Niente Anki a parte: il sito fa anche la ripetizione spaziata, ma lo scheduler è la libreria ufficiale `ts-fsrs` (non riscritto a mano).
- Niente passi di apprendimento in minuti (`enable_short_term: false`): una sessione al giorno, intervalli in giorni; "Di nuovo" ripropone la carta il giorno dopo (dal 2026-12-24; prima a fine sessione).
- Prima versione con server Python locale (`fsrs` + `state.json`), sostituita lo stesso giorno: Alessio ha voluto il sito pubblico su GitHub Pages, quindi tutto nel browser. Lo storico in localStorage si perde se si cancellano i dati del browser: per questo Esporta/Importa e l'avviso dopo 7 giorni. Sincronizzazione su D1 rimandata finché il backup a mano basta.
- Gamification minima (calendario, carte consolidate): l'evidenza sugli effetti è debole e gli streak rotti fanno mollare.
- Soluzioni da confrontare invece della correzione di Claude: costa troppo uso ogni giorno.
- Convenzione di segno: `{f,g} = X_g(f)`, così `df/dt = {f,H}`. Schuller in Geometric Anatomy usa il segno opposto; è scritto sulla carta `cm-poisson-flusso`.
- Un campo per volta (un file, una PR) invece di tutti insieme: le carte nuove entrano a 5 piccole + 1 grande al giorno, e ogni conto va verificato.
- Multilingua con una cartella per lingua (stessi id) invece di campi `{it:, en:}` dentro ogni carta: i file restano leggibili e una lingua nuova è una cartella. Il widget di feedback supporta solo it/en: nelle altre lingue mostra l'inglese.

## Log
- 2026-12-25: `structures` sulle 19 carte del primo pilota; 9 carte nuove (trasformazioni canoniche, corpo rigido, azione-angolo, Laurent, prolungamento analitico, mappe conformi e 3 esercizi): 34 di meccanica e 20 di analisi complessa
- 2026-12-24: widget note 2.1: sulla pagina resta solo il pulsante Feedback, i link al sito personale stanno nel pannello
- 2026-12-24: sessione senza ripetizioni ("Di nuovo" torna domani); le carte nuove partono dai campi meno visti
- 2026-12-23: giochi, economia, moneta (14 carte, 4 figure), logica e insiemi (11, 2), CFT e stringhe (16, 4), ricerca di Schuller (9, 3): tutti gli ambiti della mappa sono scritti, 426 carte in 23 campi
- 2026-12-23: machine learning (18 carte, 5 figure), sistemi dinamici e caos (20, 7), finanza quantitativa (18, 5); soluzione 2 di `ca-cr` completata
- 2026-12-23: topologia (16 carte, 6 figure), materia condensata (16, 7), teoria dell'informazione (19, 6)
- 2026-12-23: teoria quantistica dei campi (23 carte, 5 figure)
- 2026-12-23: relatività generale (21 carte, 6 figure); fibrati e teorie di gauge (17 carte, 4 figure)
- 2026-12-23: elettromagnetismo e relatività ristretta (19 carte, 5 figure)
- 2026-12-23: equazioni differenziali e Fourier (17 carte, 5 figure)
- 2026-12-23: meccanica statistica (21 carte, 5 figure)
- 2026-12-23: probabilità e processi stocastici (24 carte, 5 figure)
- 2026-12-23: gruppi, algebre di Lie, rappresentazioni (19 carte, 4 figure)
- 2026-12-23: meccanica quantistica (24 carte, 6 figure); domande delle prime 64 carte reimpaginate, con 14 figure
- 2026-12-23: algebra lineare e analisi funzionale (20 carte, 5 figure); codice fra apici inversi e punteggiatura attaccata alle formule
- 2026-12-22: formato approvato da Alessio; pulsante "Salta domanda", nuova impaginazione, figure, guida `docs/scrivere-carte.md`; sito solo per PC
- 2026-12-22: le 11 domande sulle carte sono diventate 26 carte nuove (16 approfondimenti, 10 esercizi); applicazioni sulle carte, campi `structures`/`applications`/`source`, tipo `esercizio`, mappa degli ambiti, geometria differenziale (19 carte da Schuller)
- 2026-12-22: 4 note dal sito portate nel ROADMAP (carte ripetute in sessione, soluzione 2 di `ca-cr`, domande su Liouville e Legendre)
- 2026-12-18: idea "carte di teoria dei giochi" (da study-pdfs, nota nel PDF di Hotz)
- 2026-12-07: sito in italiano e inglese (carte in `content/<lingua>/`, interfaccia tradotta, selettore di lingua); pronto per lo spagnolo
- 2026-11-29: 14 note dal sito portate nel ROADMAP (approfondimenti completi o link, esercizi brevi, strutture matematiche esplicite, multipoli, tecniche per EDO, domande sulle carte)
- 2026-11-21: progetto avviato; pilota con FSRS, sessione, catalogo e 19 carte (meccanica classica, analisi complessa); pubblicato su GitHub Pages con progressi nel browser
