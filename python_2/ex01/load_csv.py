import pandas as pd


def load(path: str) -> pd.DataFrame:
    """Load a CSV file, print its dimensions, and return the table.

    Dimensions are (rows, columns), header included in the column count.
    A bad path or a bad file prints an error and returns None.
    """
    try:
        if not isinstance(path, str):
            raise AssertionError("path must be a string")
        if not path.lower().endswith(".csv"):
            raise AssertionError("file must be a .csv")
        # utf-8-sig removes the hidden BOM some Gapminder files start with.
        # Without it, the first column would be named "\\ufeffcountry".
        dataset = pd.read_csv(path, encoding="utf-8-sig")
        print(f"Loading dataset of dimensions {dataset.shape}")
        return dataset
    except Exception as error:
        print(f"Error: {error}")
        return None


def main() -> None:
    """Load the life-expectancy file when this module is run directly."""
    try:
        print(load("life_expectancy_years.csv"))
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
