# Kanban Board

Questo è un semplice sistema di gestione delle attività basato su un kanban board. 
Consente di aggiungere, rimuovere e spostare attività tra diverse fasi (To Do, In Progress, Done). 
Inoltre, è possibile assegnare utenti alle attività e filtrare le attività per utente o stato.

## Struttura del Progetto

- `main.py`: il file principale per eseguire l'applicazione.
- `models.py`: definisce le classi e i modelli dati utilizzati nell'applicazione.
- `README.md`: documentazione del progetto.

## Come si Usa?

1. **Mostra bacheca**: visualizza tutte le attività suddivise per stato.
2. **Aggiungi utente**: aggiunge un nuovo utente al sistema.
3. **Rimuovi utente**: rimuove un utente esistente e dissocia le sue attività.
4. **Aggiungi attività**: crea una nuova attività specificando titolo, descrizione, stato e assegnatario.
5. **Sposta attività**: cambia lo stato di un'attività esistente.
6. **Assegna attività**: assegna un utente a un'attività.
7. **Rimuovi attività**: elimina un'attività esistente.
8. **Esci**: chiude l'applicazione.

## Esempi di Utilizzo

- Per aggiungere un'attività: vai su "Aggiungi attività" nel menu e segui le istruzioni.
- Per spostare un'attività: seleziona l'attività da spostare e poi scegli il nuovo stato tra cui "To Do", "In Progress" e "Done".
- Per assegnare un'attività a un utente: durante la creazione o modifica dell'attività, scegli un utente dall'elenco degli utenti disponibili.

## Note

- Assicurati di avere Python e le librerie necessarie installate prima di eseguire il progetto.
- Puoi modificare il file `models.py` per personalizzare le classi e i modelli dati secondo le tue esigenze.