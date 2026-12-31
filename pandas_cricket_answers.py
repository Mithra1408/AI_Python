

import pandas as pd


# Question 1 – Matches per season
def matches_per_season(matches):
    return matches.groupby("year").size()


# Question 2 – Does winning the toss help?
def toss_impact(matches):
    completed = matches[matches["winner"].notna()]
    return (completed["toss_winner"] == completed["winner"]).mean()


# Question 3 – Bat or field first?
def decision_results(matches):
    completed = matches[matches["winner"].notna()].copy()

    completed["toss_won"] = (
        completed["toss_winner"] == completed["winner"]
    )

    return completed.groupby("toss_decision")["toss_won"].mean()


# Question 4 – Top scorer of every season
def top_scorers(matches, deliveries):
    data = deliveries.merge(
        matches[["match_id", "year"]],
        on="match_id"
    )

    totals = data.groupby(
        ["year", "batter"]
    )["batsman_runs"].sum().reset_index()

    totals = totals.rename(
        columns={"batsman_runs": "runs"}
    )

    totals = totals.sort_values(
        ["year", "runs"],
        ascending=[True, False]
    )

    result = totals.drop_duplicates(
        subset="year",
        keep="first"
    )

    return result[["year", "batter", "runs"]].reset_index(drop=True)


# Question 5 – High-scoring venues
def venue_scores(matches, deliveries, min_matches=20):
    data = deliveries.merge(
        matches[["match_id", "venue"]],
        on="match_id"
    )

    first = data[data["inning"] == 1]

    totals = first.groupby(
        ["match_id", "venue"]
    )["total_runs"].sum().reset_index()

    result = totals.groupby("venue")["total_runs"].agg(
        matches="count",
        avg_score="mean"
    )

    result = result[result["matches"] >= min_matches]

    return result.sort_values(
        "avg_score",
        ascending=False
    )


# Question 6 – Win rate of every team
def team_win_rates(matches):
    completed = matches[matches["winner"].notna()]

    teams = completed.melt(
        id_vars=["match_id", "winner"],
        value_vars=["team1", "team2"],
        value_name="team"
    )

    result = teams.groupby("team").agg(
        played=("match_id", "count"),
        won=(
            "winner",
            lambda x: (
                x == teams.loc[x.index, "team"]
            ).sum()
        )
    )

    result["win_rate"] = result["won"] / result["played"]

    return result.sort_values(
        "win_rate",
        ascending=False
    )


# Question 7 – Fastest scorers
def strike_rates(deliveries, min_balls=500):
    data = deliveries[
        deliveries["extras_type"] != "wides"
    ]

    result = data.groupby("batter").agg(
        runs=("batsman_runs", "sum"),
        balls=("batter", "count")
    )

    result = result[result["balls"] >= min_balls]

    result["strike_rate"] = (
        100 * result["runs"] / result["balls"]
    )

    return result.sort_values(
        "strike_rate",
        ascending=False
    )


# Question 8 – Has the game become faster?
def phase_table(matches, deliveries):
    data = deliveries.merge(
        matches[["match_id", "year"]],
        on="match_id"
    )

    def get_phase(over):
        if over <= 5:
            return "powerplay"
        elif over <= 14:
            return "middle"
        else:
            return "death"

    data["phase"] = data["over"].apply(get_phase)

    result = data.pivot_table(
        index="year",
        columns="phase",
        values="total_runs",
        aggfunc="mean"
    )

    return result[["powerplay", "middle", "death"]]


