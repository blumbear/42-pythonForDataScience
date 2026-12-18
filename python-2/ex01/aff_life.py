from load_csv import load
import matplotlib.pyplot as plt
import pandas as pd

import pandas as pd
import matplotlib.pyplot as plt

def plot_country(df: pd.DataFrame, country: str):
    # Récupérer les données du pays
    data = df.loc[df["country"] == country]

    if data.empty:
        print(f"Pays '{country}' introuvable")
        return

    # Extraire les années et les valeurs
    years = data.columns[1:].astype(int)
    values = pd.to_numeric(data.iloc[0, 1:], errors="coerce")

    # Afficher le graphique
    plt.plot(years, values)
    plt.xlabel("Year")
    plt.ylabel("Life Expectancy")
    plt.title(f"{country} Life expectancy Projections")
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    try:
        df = load("life_expectancy_years.csv")
        plot_country(df, "France")
        plot_country(df, "Botswana")
    except:
        print("exit")