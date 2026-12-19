
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from IPython.display import display

sns.set_style("whitegrid")

DATA_FOLDER = Path(__file__).parent

folder = Path(DATA_FOLDER)

matches_file = next(
    (p for p in folder.rglob("*")
     if p.is_file() and p.name.lower() == "matches.csv"),
    None
)

deliveries_file = next(
    (p for p in folder.rglob("*")
     if p.is_file() and p.name.lower() == "deliveries.csv"),
    None
)

if matches_file is None or deliveries_file is None:
    raise FileNotFoundError("CSV files not found. Check DATA_FOLDER.")

matches = pd.read_csv(matches_file)
deliveries = pd.read_csv(deliveries_file)

matches.columns = matches.columns.str.strip().str.lower()
deliveries.columns = deliveries.columns.str.strip().str.lower()

match_id_col = "id" if "id" in matches.columns else "match_id"
innings_col = "inning" if "inning" in deliveries.columns else "innings"

print("Matches Dataset:")
print(matches.head())

print("Deliveries Dataset:")
print(deliveries.head())

print("\nMatches Shape:", matches.shape)
print("Deliveries Shape:", deliveries.shape)

print("\nMissing Values in Matches:")
print(matches.isnull().sum())

print("\nMissing Values in Deliveries:")
print(deliveries.isnull().sum())

team_wins = matches["winner"].dropna().value_counts()

print("\nTeam-wise Wins:")
print(team_wins)

print("\nMost Successful Team:", team_wins.index[0])
print("Total Wins:", team_wins.iloc[0])

plt.figure(figsize=(12, 6))
team_wins.head(10).plot(kind="bar", color="skyblue")
plt.title("Top 10 IPL Teams by Total Wins")
plt.xlabel("Teams")
plt.ylabel("Number of Wins")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

if "season" in matches.columns:
    matches["season_analysis"] = matches["season"]
else:
    matches["season_analysis"] = pd.to_datetime(
        matches["date"], errors="coerce"
    ).dt.year

first_innings = deliveries[
    deliveries[innings_col] == 1
]

first_scores = first_innings.groupby(
    "match_id"
)["total_runs"].sum().reset_index()

first_scores.columns = ["match_id", "first_innings_score"]

season_data = matches[
    [match_id_col, "season_analysis"]
].copy()

season_data.columns = ["match_id", "season"]

season_scores = pd.merge(
    season_data,
    first_scores,
    on="match_id",
    how="inner"
)

season_average = season_scores.groupby(
    "season"
)["first_innings_score"].mean()

print("\nAverage First Innings Score by Season:")
print(season_average.round(2))

plt.figure(figsize=(12, 6))
season_average.plot(kind="line", marker="o", color="blue")
plt.title("Average First Innings Score Across IPL Seasons")
plt.xlabel("Season")
plt.ylabel("Average Runs")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()

innings_scores = deliveries[
    deliveries[innings_col].isin([1, 2])
].groupby(
    ["match_id", innings_col]
)["total_runs"].sum().reset_index()

venue_data = matches[
    [match_id_col, "venue"]
].copy()

venue_data.columns = ["match_id", "venue"]

venue_scores = pd.merge(
    innings_scores,
    venue_data,
    on="match_id",
    how="inner"
)

venue_average = venue_scores.groupby(
    "venue"
)["total_runs"].agg(["mean", "count"])

venue_average = venue_average[
    venue_average["count"] >= 20
].sort_values("mean", ascending=False)

print("\nTop 10 High-Scoring Venues:")
print(venue_average.head(10).round(2))

plt.figure(figsize=(12, 6))
venue_average.head(10)["mean"].plot(kind="bar", color="orange")
plt.title("Top 10 High-Scoring IPL Venues")
plt.xlabel("Venue")
plt.ylabel("Average Runs Per Innings")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

player_awards = matches[
    "player_of_match"
].dropna().value_counts()

print("\nTop 10 Players with Most Player of the Match Awards:")
print(player_awards.head(10))

plt.figure(figsize=(12, 6))
player_awards.head(10).plot(kind="bar", color="green")
plt.title("Top 10 Players with Most Player of the Match Awards")
plt.xlabel("Players")
plt.ylabel("Number of Awards")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

print("\nFINAL FINDINGS")

print(
    f"\n1. Most winning team: {team_wins.index[0]} "
    f"with {team_wins.iloc[0]} wins."
)

print(
    f"\n2. Highest scoring season: {season_average.idxmax()} "
    f"with an average of {season_average.max():.2f} runs."
)

if not venue_average.empty:
    print(
        f"\n3. Highest scoring venue: {venue_average.index[0]} "
        f"with an average of {venue_average.iloc[0]['mean']:.2f} runs."
    )

print(
    f"\n4. Top Player of the Match: {player_awards.index[0]} "
    f"with {player_awards.iloc[0]} awards."
)

print("\nCONCLUSION")

print("""
IPL match data was analysed using Python and Pandas.
Team performance, season-wise scoring trends, venue-wise
scores and player awards were explored.

Four visualizations were created using Matplotlib.
The project demonstrates data loading, grouping, filtering,
aggregation and data visualization.
""")

print("IPL Stats Explorer Completed Successfully!")
