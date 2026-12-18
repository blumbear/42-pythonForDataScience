import pandas as pd
import matplotlib.pyplot as plt
from load_csv import load


def plot(year: int=1900):
    gdp = load("income_per_person_gdppercapita_ppp_inflation_adjusted.csv")
    life = load("life_expectancy_years.csv")

    if gdp is None or life is None:
        return

    gdp = gdp[["country", str(year)]]
    life = life[["country", str(year)]]

    df = pd.merge(gdp, life, on="country", suffixes=("_gdp", "_life"))

    df[f"{year}_gdp"] = df[f"{year}_gdp"].apply(convert_pop)
    df[f"{year}_life"] = pd.to_numeric(
        df[f"{year}_life"], errors="coerce"
    )

    df = df.dropna()

    plt.scatter(
        df[f"{year}_gdp"],
        df[f"{year}_life"],
        label="Countries"
    )

    plt.xlabel("Gross Domestic Product per capita")
    plt.ylabel("Life Expectancy")
    plt.title(f"{year}")
    plt.legend()
    plt.grid(True)

    plt.show()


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


if __name__ == "__main__":
    plot()
    plot(2005)