import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator

from load_csv import load


def to_people(value) -> float:
    """Convert a Gapminder population cell into a number of people.

    The file does not store plain integers. It uses a suffix:
    'k' means thousand, 'M' means million, 'B' means billion.
    Example: '2.5M' becomes 2500000.
    """
    text = str(value).strip()
    units = {
        "k": 1_000,
        "M": 1_000_000,
        "B": 1_000_000_000,
    }
    last_character = text[-1]
    if last_character in units:
        return float(text[:-1]) * units[last_character]
    return float(text)


def format_population(value, _position) -> str:
    """Write a tick label as 20M, 500k, 1.2B, and so on."""
    if value >= 1_000_000_000:
        return f"{value / 1_000_000_000:.1f}B"
    if value >= 1_000_000:
        return f"{value / 1_000_000:.0f}M"
    if value >= 1_000:
        return f"{value / 1_000:.0f}k"
    return f"{value:.0f}"


def show_graph(dataset, country_to_compare: str) -> None:
    """Plot both populations from 1800 to 2050 on the same axes."""
    CAMPUS_COUNTRY: Final[str] = "Belgium"
    colors = {
        CAMPUS_COUNTRY: "blue",
        country_to_compare: "green"
    }
    year_columns = []
    years = []
    for column in dataset.columns[1:]:
        year = int(column)
        if 1800 <= year <= 2050:
            year_columns.append(column)
            years.append(year)

    plt.figure()
    for country in (CAMPUS_COUNTRY, country_to_compare):
        row = dataset.query("country == @country")
        if row.empty:
            raise AssertionError(f"{country} was not found in the dataset")
        # The cells are strings such as "18.1M". Convert each one.
        population = [to_people(cell) for cell in row.iloc[0][year_columns]]
        plt.plot(years, population, label=country, color=colors[country])

    plt.title(f"Population Projections")
    plt.xlabel("Year")
    plt.ylabel("Population")
    plt.legend(title="Country")
    plt.legend(loc="lower right")
    ax = plt.gca()
    ax.set_xlim(1800, 2050)
    ax.xaxis.set_major_locator(MultipleLocator(40))
    ax.yaxis.set_major_locator(MultipleLocator(20_000_000))
    ax.yaxis.set_major_formatter(FuncFormatter(format_population))
    plt.show()


def main() -> None:
    """Compare Brazil (our campus) with a valid country."""
    try:
        dataset = load("population_total.csv")
        if dataset is None:
            return
        # France is the country used in the subject's example graph.
        # You can replace it with any other country name from the CSV.
        country = "France"
        show_graph(dataset, country)
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
