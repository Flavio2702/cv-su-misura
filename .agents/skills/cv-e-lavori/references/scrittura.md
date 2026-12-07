# Scrivere fatti, non formule

Vale per CV e lettere. Lo scopo è togliere il testo generico, non nascondere
l'uso dell'AI né superare un rilevatore. Le regole sono scelte di stile: nessuna
prova da sola che un testo sia generato e nessuna garantisce un colloquio.

## Regole

1. Un fatto per punto. Nomi concreti al posto di categorie.
2. Ogni numero con il suo metodo, così regge una domanda in colloquio.
3. Verbi che dicono cosa è stato fatto; niente «responsabile di» senza un'azione.
4. Frasi di lunghezza diversa. Niente elenchi di tre per abitudine; un elenco di
   strumenti o fatti reali va bene.
5. Niente chiusure di commento («…, garantendo efficienza»). Un gerundio che
   spiega come, o che contiene una misura, può restare.
6. Niente contrapposizioni a effetto («non solo X, ma Y», «X piuttosto che Y»).
7. Niente autoritratti («appassionato», «dinamico»): parlano i fatti.
8. Ripetere la stessa parola chiave va bene; non cercare sinonimi a ogni frase.
9. Punteggiatura semplice, senza trattini lunghi. Grassetto solo per i nomi.
10. Leggi il profilo ad alta voce: la persona lo direbbe così? Se il testo
    potrebbe essere di chiunque, manca un fatto specifico. Se manca, chiedilo.

`scripts/verifica_testo.py` applica una parte di queste regole. Usa
[parole-vietate.txt](parole-vietate.txt) (errori) e
[vocabolario-ai.txt](vocabolario-ai.txt) (avviso da due parole diverse).
Gli avvisi possono essere falsi allarmi: valuta la frase, non inseguire il punteggio.

## Fonti, consultate il 4 dicembre 2026

- [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing),
  Wikipedia: guida descrittiva nata per le voci dell'enciclopedia. I segnali
  contano insieme, cambiano con i modelli e nessuno basta da solo.
- [Wiles, Munyikwa e Horton](https://www.nber.org/papers/w30886), esperimento su un
  mercato del lavoro online: l'aiuto algoritmico alla scrittura del CV ha
  aumentato le assunzioni. Consultato il riassunto dello studio.
- [Russell, Karpinska e Iyyer](https://aclanthology.org/2025.acl-long.267): chi usa
  spesso gli LLM per scrivere riconosce bene i testi generati. Articoli in inglese,
  non CV. Consultato il riassunto dello studio.

Adattare queste indicazioni ai CV italiani è una scelta del progetto, non un
risultato degli studi.
