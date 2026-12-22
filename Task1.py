
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

sns.set_style("whitegrid")

DATA_FILE = Path("ipl_matches.csv")

if not DATA_FILE.exists():
    raise FileNotFoundError(
        "ipl_matches.csv not found. Keep the CSV file in the same folder as this script."
    )

matches = pd.read_csv(DATA_FILE)

matches.columns = matches.columns.str.strip().str.lower()

print("IPL MATCHES DATASET")
print(matches.head())

print("\nDataset Shape:", matches.shape)

print("\nMissing Values:")
print(matches.isnull().sum())

# 1. Team-wise Wins

team_wins = matches["winner"].dropna().value_counts()

print("\nTEAM-WISE WINS")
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

# 2. Average First Innings Score by Season

season_average = matches.groupby(
    "season"
)["first_innings_runs"].mean()

print("\nAVERAGE FIRST INNINGS SCORE BY SEASON")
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

# 3. Top 10 High-Scoring Venues

innings_data = pd.concat([
    matches[["venue", "first_innings_runs"]].rename(
        columns={"first_innings_runs": "runs"}
    ),
    matches[["venue", "second_innings_runs"]].rename(
        columns={"second_innings_runs": "runs"}
    )
])

venue_average = innings_data.groupby(
    "venue"
)["runs"].agg(["mean", "count"])

venue_average = venue_average[
    venue_average["count"] >= 20
].sort_values("mean", ascending=False)

print("\nTOP 10 HIGH-SCORING VENUES")
print(venue_average.head(10).round(2))

plt.figure(figsize=(12, 6))
venue_average.head(10)["mean"].plot(
    kind="bar", color="orange"
)
plt.title("Top 10 High-Scoring IPL Venues")
plt.xlabel("Venue")
plt.ylabel("Average Runs Per Innings")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

# 4. Player of the Match Awards

player_awards = matches[
    "player_of_match"
].dropna().value_counts()

print("\nTOP 10 PLAYERS WITH MOST PLAYER OF THE MATCH AWARDS")
print(player_awards.head(10))

plt.figure(figsize=(12, 6))
player_awards.head(10).plot(
    kind="bar", color="green"
)
plt.title("Top 10 Players with Most Player of the Match Awards")
plt.xlabel("Players")
plt.ylabel("Number of Awards")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()

# FINAL FINDINGS

print("\n========== FINAL FINDINGS ==========")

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



