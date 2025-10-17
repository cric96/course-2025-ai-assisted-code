"""
This script visualizes my main expenses and incomes over the months.
The data is stored in a CSV file named "data.csv".
The CSV file has the following columns:
Data, Descrizione, Categoria, Importo, Tipo
"""



import pandas as pd
import matplotlib.pyplot as plt

def load_data(filename="data.csv"):
    return pd.read_csv(filename)

def plot_incomes(data):

def plot_expenses_per_day(data):
    
# consider date like this: 01/10/2024
def plot_monthly_balance(data):

def plot_expenses_by_category(data):

def main():
    data = load_data()
    plot_incomes(data)
    plot_expenses_per_day(data)
    plot_monthly_balance(data)
    plot_expenses_by_category(data)

if __name__ == "__main__":
    main()