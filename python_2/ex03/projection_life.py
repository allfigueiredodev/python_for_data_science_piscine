import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

from load_csv import load

def format_gdp(value, _position) -> str:
    """Show 1000 as 1k and leave smaller numbers as they are."""
    if value >= 1000:
        return f"{value / 1000:.0f}k"
    return f"{value:.0f}"

def project_year(income, life, year: str) -> None:
    """Scatter GDP against life expectancy for one year.

    One dot is one country. The X axis is income (GDP per person).
    The Y axis is how long people live.
    A log scale is used on X because a rich country can earn many
    times more than a poor one. Without it, most dots pile up on
    the left and the shape of the relationship is hard to see.
    """
    if year not in income.columns or year not in life.columns:
        raise AssertionError(f"year {year} is missing from a dataset")

    # suffixes rename the two "1900" columns so they do not collide.
    merged = income[["country", year]].merge(
        life[["country", year]],
        on="country",
        suffixes=("_gdp", "_life"),
    )
    merged = merged.dropna()
    gdp_column = f"{year}_gdp"
    life_column = f"{year}_life"

    plt.scatter(
        merged[gdp_column].astype(float),
        merged[life_column].astype(float),
        label="Country",
    )
    plt.xscale("log")
    plt.xticks([300, 1000, 10000], ["300", "1k", "10k"])
    ax = plt.gca()
    ax.xaxis.set_major_formatter(FuncFormatter(format_gdp))
    plt.title(year)
    plt.xlabel("Gross domestic product")
    plt.ylabel("Life Expectancy")
    plt.show()


def main() -> None:
    """Load both datasets and draw the 1900 projection."""
    try:
        income = load(
            "income_per_person_gdppercapita_ppp_inflation_adjusted.csv"
        )
        life = load("life_expectancy_years.csv")
        if income is None or life is None:
            return
        project_year(income, life, "1900")
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
