import matplotlib.pyplot as plt

from load_csv import load


def show_country(dataset, country: str) -> None:
    """Draw life expectancy of one country, one point per year.

    The CSV is stored with countries as rows and years as columns.
    We read that one row and use the year names as the X axis.
    """
    if "country" not in dataset.columns:
        raise AssertionError("dataset has no country column")
    row = dataset.query("country == @country")
    if row.empty:
        raise AssertionError(f"{country} was not found in the dataset")

    years = [int(column) for column in dataset.columns[1:]]
    values = row.iloc[0, 1:].astype(float)

    plt.plot(years, values, label=country)
    plt.title(f"{country} Life expectancy Projections")
    plt.xlabel("Year")
    plt.ylabel("Life expectancy")
    plt.legend()
    plt.grid(True)
    plt.show()


def main() -> None:
    """Plot Brazil, the country of the 42 São Paulo campus."""
    try:
        dataset = load("life_expectancy_years.csv")
        if dataset is None:
            return
        show_country(dataset, "Brazil")
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
