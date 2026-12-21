import pandas as pd


def load(path: str) -> pd.DataFrame:
    try:
        return pd.read_csv(path)
    except FileNotFoundError as e:
        print(e)
        raise
    except UnicodeDecodeError as e:
        print(e)
        raise