# Obiettivo

In questa parte di esercitazione ci focalizzeremo sull'utilizzo di Copilot per generare codice in modo più esplicito, andando oltre il semplice autocompletamento. In particolare, sfrutteremo l'uso della chat inline di Copilot per guidare la generazione del codice.

# Esercizio

1. **Generazione di codice con Copilot Chat:**
    - Apri il file `main.py`
    - Considera l'esercizio precedente.
    - All'inizio del file, premi `ctrl + i` (o `cmd + i` su Mac) per aprire la chat inline di Copilot.
    - Scrivi un messaggio che descriva l'obiettivo generale del programma.
    - Invia il messaggio e prova ad eseguire il codice generato.
    - Funziona tutto? Se no, sempre via chat e selezionando tutto il codice (o parti di codice) cerca di farlo funzionare.
    - Prova anche con i diversi modelli messi a disposizione.

2. **Modifica del codice con Copilot inline chat:**
    - Vai in kanban.
    - Usa il comando `/explain` per capire il codice che già c'è.
    - Aggiungi la documentazione con `/doc` per ogni classe in `models`.
    - Aggiungi i test con `/test` per `Project` in `models`.
    - Verifica che tutti i test passino.
    - Se non vanno, prova ad usare `/fix`.
    - Fai fare il refactoring del main, in modo che usi più funzioni possibili.
    - Fai queste prove usando diversi modelli, per capire l'impatto.

3. **Cambia lo stile del tuo agent:**
    - Crea un nuovo file, ad esempio `draw_flower.py`.
    - Chiedi a Copilot di scrivere un programma per disegnare un fiore. Ad esempio, puoi scrivere nella chat:
      ```
      Scrivi un programma Python che disegni un fiore
      ```
    - Esegui il codice generato per vedere il risultato.
    - Ora, crea un file chiamato `.github/copilot-instructions.md` nella root del progetto con il seguente contenuto:
      ```
      You are a Python programmer who always uses the seaborn library for drawing, writes clean code, defines multiple functions (each with at least 5 lines), always uses complete and descriptive variable and function names, and never uses magic numbers. Avoid unnecessary comments.
      ```
    - Torna su `draw_flower.py` e chiedi nuovamente a Copilot di generare il programma per disegnare un fiore, osservando come cambia lo stile del codice prodotto.
    - Prova a variare le istruzioni nel file `.github/copilot-instructions.md` per vedere l'impatto sul codice generato.


**Esempio di prompt per la chat:**
```
Scrivi un programma Python che disegni un fiore
```

**Esempio di contenuto per `copilot.instructions.md`:**
```
You are a Python programmer who always uses the seaborn library for drawing, writes clean code, defines multiple functions (each with at least 5 lines), always uses complete and descriptive variable and function names, and never uses magic numbers. Avoid unnecessary comments.
```