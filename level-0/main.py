"""
This script visualizes my main expenses and incomes over the months.
The data is stored in a CSV file named "data.csv".
The CSV file has the following columns:
Data, Descrizione, Categoria, Importo, Tipo

I grafici devono essere salvati come file PNG con una risoluzione di 300 dpi.
"""



import pandas as pd
import matplotlib.pyplot as plt

def load_data(filename="data.csv"):
    """Carica i dati dal CSV e converte le date in formato datetime."""
    

def plot_incomes(data):
    """Crea un grafico a barre che mostra le entrate totali per ogni mese."""
    

def plot_expenses_per_day(data):
    """Crea un grafico a linee che mostra l'andamento delle spese giornaliere nel tempo."""
     
# consider date like this: 01/10/2024
def plot_monthly_balance(data):
    """Crea un grafico a barre che confronta entrate e uscite mensili."""
    

def plot_expenses_by_category(data):
    """Crea un grafico a torta che mostra la distribuzione delle spese per categoria, raggruppando quelle minori in 'Altro'."""
    

def main():
    """Funzione principale che carica i dati e genera tutti i grafici."""
    data = load_data()
    plot_incomes(data)
    plot_expenses_per_day(data)
    plot_monthly_balance(data)
    plot_expenses_by_category(data)

if __name__ == "__main__":
    main()