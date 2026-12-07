# Leggibilità per i software di selezione

Un ATS estrae il testo del file e lo trasforma in campi ricercabili. I fornitori
non pubblicano come ordinano i candidati: queste regole riducono i problemi di
lettura, non promettono un punteggio o il superamento di un filtro.

## Cosa documentano i fornitori, al 4 dicembre 2026

- Greenhouse indica tra le [cause di lettura incompleta](https://support.greenhouse.io/hc/en-us/articles/200989175-Unsuccessful-resume-parse):
  file oltre 2,5 MB, grafica e foto, tabelle, colonne, contatti in intestazioni o
  caselle di testo, lettere spaziate, sezioni poco chiare, titoli incompleti.
- Greenhouse [accetta](https://support.greenhouse.io/hc/en-us/articles/360052218132)
  DOC, DOCX, PDF, RTF e TXT. La funzione
  [Upload My Experience](https://doc.workday.com/admin-guide/en-us/human-capital-management/talent/professional-profiles/dan1370796362689.html)
  di Workday non legge file basati su immagini.
- Textkernel dichiara di [leggere bene il 90%](https://textkernel.com/learn-support/blog/improving-extraction-from-column-resumes)
  dei CV a colonne del proprio test: alcuni parser le gestiscono, non tutti.

## Scelte del progetto

- Una colonna, con ordine visivo uguale all'ordine di lettura.
- Sezioni con nomi comuni e contatti scritti come testo, in alto.
- «Ruolo - Organizzazione | date» su una riga. Un solo formato di date: solo anni
  se i mesi non sono documentati, mai mesi dedotti.
- PDF testuale e leggero. DOCX solo se il portale lo chiede: qui non è generato.
- Foto facoltativa: spiega il possibile problema di lettura e lascia decidere.
- Parola esatta dell'annuncio quando descrive lo stesso fatto, più il termine
  concreto. Sigla e forma estesa la prima volta. Niente testo nascosto o riempitivi.

In `private/controlli.json` configura `sezioni`, `contatti_in_alto`, `max_mb` e,
se vuoi uniformità, `un_solo_font`. `verifica_cv.py` confronta PDFium, pypdf e,
se installato, pdftotext. Sono lettori comuni, non gli ATS reali.
