# Radici: istruzioni per Claude

Segui il protocollo globale di `ROADMAP.md` (`~/.claude/rules/alessio-preferences.md`, sezione "Every project"). Il `CLAUDE.md` di un progetto contiene solo regole specifiche del progetto.

- Sito statico pubblico su GitHub Pages (repo pubblico). In locale: `python -m http.server 8770` (config `radici` in
  `Projects_Git/.claude/launch.json`). Verifica: `python check.py`, poi la pagina nel browser.
- Scheduling con `ts-fsrs` (ESM da jsDelivr, versione fissata) in `app.js`; progressi in `localStorage` (`radici-state`).
  Nel browser di Alessio sono il suo storico reale: provare l'interfaccia solo nel browser di anteprima, mai cancellare dati suoi.
- Alessio lo usa **solo da PC** (2026-12-22): niente verifiche né adattamenti per il telefono.
- Prima di scrivere o modificare carte leggere `docs/scrivere-carte.md` (contenuto, aspetto, figure, lingue); ordine degli ambiti in `docs/mappa-ambiti.md`.
- Repo pubblico: niente dati personali nei file.
- Contenuto (`content/*.yaml`): correttezza prima della quantità, ogni passaggio verificato. Gli `id` non si cambiano mai.
  Ogni carta grande ha, dove esistono, più soluzioni da campi diversi; i risultati presi da un altro campo vanno in `uses`,
  i ponti in `connections` (Alessio vuole che le connessioni fra campi siano il centro del metodo).
- Le soluzioni sono da confrontare da solo: niente correzione di Claude nella routine quotidiana (costa uso).
- Multilingua: l'italiano (`content/it/`) è la fonte; ogni altra lingua (`content/en/`, poi `es`) ha gli stessi file e id.
  Ogni modifica a una carta va portata in tutte le lingue nello stesso commit; `check.py` controlla id, struttura e matematica.
  I testi dell'interfaccia stanno nel dizionario `T` di `app.js`; `kind` resta il valore italiano (enum interno).
