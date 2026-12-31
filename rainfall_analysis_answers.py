
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


MONTHS = [
    "jan", "feb", "mar", "apr", "may", "jun",
    "jul", "aug", "sep", "oct", "nov", "dec"
]


def new_ax(ax=None):
    """Use the supplied axes, or create a new one."""
    if ax is None:
        _, ax = plt.subplots(figsize=(10, 5))
    return ax


def place(rain, name):
    """Return data for one subdivision, indexed by year."""
    result = rain[rain["subdivision"] == name].copy()
    return result.set_index("year").sort_index()


# Question 1 – Is it getting drier? (Trend)
def chart_trend(rain, name, window=10, min_years=7, ax=None):
    """Plot annual rainfall and its moving average for one place."""
    ax = new_ax(ax)
    annual = place(rain, name)["annual"].sort_index()
    moving_average = annual.rolling(
        window=window,
        min_periods=min_years
    ).mean()

    ax.plot(annual.index, annual.values, color="grey",
            linewidth=1, label="Annual rainfall")
    ax.plot(moving_average.index, moving_average.values,
            color="blue", linewidth=3,
            label=f"{window}-year moving average")

    ax.set_title(f"Annual rainfall trend – {name}")
    ax.set_xlabel("Year")
    ax.set_ylabel("Rainfall (mm)")
    ax.legend()
    return ax


# Question 2 – Who gets the most rain? (Comparison)
def chart_comparison(rain, highlight, ax=None):
    """Compare average annual rainfall across subdivisions."""
    ax = new_ax(ax)
    average = rain.groupby("subdivision")["annual"].mean()
    average = average.sort_values(ascending=True)

    colours = [
        "orange" if subdivision == highlight else "grey"
        for subdivision in average.index
    ]

    ax.barh(average.index, average.values, color=colours)
    ax.invert_yaxis()
    ax.set_xlim(left=0)
    ax.set_title("Average annual rainfall by subdivision")
    ax.set_xlabel("Average annual rainfall (mm)")
    ax.set_ylabel("Subdivision")
    return ax


# Question 3 – How reliable is the rain? (Distribution)
def chart_distribution(rain, names, ax=None):
    """Compare annual rainfall distributions using horizontal box plots."""
    ax = new_ax(ax)

    data = rain[rain["subdivision"].isin(names)][
        ["subdivision", "annual"]
    ].dropna()

    medians = data.groupby("subdivision")["annual"].median()
    order = medians.sort_values(ascending=False).index.tolist()

    sns.boxplot(
        data=data,
        x="annual",
        y="subdivision",
        order=order,
        orient="h",
        ax=ax
    )

    ax.set_title("Year-to-year variation in annual rainfall")
    ax.set_xlabel("Annual rainfall (mm)")
    ax.set_ylabel("Subdivision")
    return ax


# Question 4 – When does the rain fall? (Composition)
def chart_months(rain, names, ax=None):
    """Show each month's percentage share of average annual rainfall."""
    ax = new_ax(ax)

    monthly = (
        rain[rain["subdivision"].isin(names)]
        .groupby("subdivision")[MONTHS]
        .mean()
        .reindex(names)
    )

    percentages = monthly.div(monthly.sum(axis=1), axis=0) * 100

    sns.heatmap(
        percentages,
        annot=True,
        fmt=".1f",
        cmap="Blues",
        ax=ax,
        cbar_kws={"label": "Share of average annual rainfall (%)"}
    )

    ax.set_title("Monthly share of average annual rainfall")
    ax.set_xlabel("Month")
    ax.set_ylabel("Subdivision")
    return ax


# Question 5 – Can June warn us about November? (Relationship)
def chart_relationship(rain, name, ax=None):
    """Plot June–September rainfall against October–December rainfall."""
    ax = new_ax(ax)
    data = place(rain, name)[["jun_sep", "oct_dec"]].dropna()

    correlation = data["jun_sep"].corr(data["oct_dec"])

    ax.scatter(data["jun_sep"], data["oct_dec"])
    ax.set_title(
        f"Southwest vs northeast monsoon – {name} (r = {correlation:.2f})"
    )
    ax.set_xlabel("June–September rainfall (mm)")
    ax.set_ylabel("October–December rainfall (mm)")
    return ax


# Question 6 – Repair a misleading chart
def chart_decades(rain, name, ax=None):
    """Plot average annual rainfall per decade with honest labels and scale."""
    ax = new_ax(ax)
    annual = place(rain, name)["annual"].dropna().sort_index()

    decade_groups = annual.groupby((annual.index // 10) * 10)
    average = decade_groups.mean()

    labels = []
    for _, values in decade_groups:
        first_year = int(values.index.min())
        last_year = int(values.index.max())
        labels.append(f"{first_year}-{str(last_year)[-2:]}")

    ax.bar(labels, average.values, color="grey")
    ax.set_ylim(bottom=0)
    ax.set_title(f"Average annual rainfall by decade – {name}")
    ax.set_xlabel("Decade")
    ax.set_ylabel("Average annual rainfall (mm)")
