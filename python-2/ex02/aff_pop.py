from load_csv import load
import matplotlib.pyplot as plt
import pandas as pd

import pandas as pd
import matplotlib.pyplot as plt

def convert_pop(value):
    if pd.isna(value):
        return float("nan")

    value = str(value).strip()

    if value.endswith("M"):
        return float(value[:-1]) * 1_000_000
    elif value.endswith("k"):
        return float(value[:-1]) * 1_000
    elif value.endswith("B"):
        return float(value[:-1]) * 1_000_000_000

    return float(value)

import pandas as pd
import matplotlib.pyplot as plt

def plot_pop(df: pd.DataFrame, tab: list):

    errors = [country for country in tab if country not in df["country"].values]

    if errors:
        print(f"Pays {errors} introuvables")
        return

    if not tab:
        print("Aucun pays sélectionné")
        return

    years = df.columns.drop("country").astype(int)

    plt.figure(figsize=(12, 6))

    for country in tab:
        data = df.loc[df["country"] == country]

        values = data.iloc[0].drop("country").apply(convert_pop)

        plt.plot(years, values.to_numpy(dtype=float), label=country)

    plt.xlabel("Year")
    plt.ylabel("Population")
    plt.title("Population Projections")
    plt.legend()
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    try:
        df = load("population_total.csv")
        plot_pop(df, ["France", "Belgium", "Benin", "Barbados"])
    except:
        print("exit")