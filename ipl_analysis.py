import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Dataset/IPLMatches.csv", low_memory=False)

print("Shape:", df.shape)
print("\nColumns:")
print(df.columns.tolist())

print(df.duplicated().sum())
print(df.isnull().sum())

print(df.info())
print(df.describe())
print(df.drop_duplicates())
print("Total Matches:",len(df))

print(df["season"].unique())
teams = pd.concat([
    df["batting_team"],
    df["bowling_team"]
])

print("Total Teams:", teams.nunique())
print(teams.unique())

# Match-level data
matches = df.drop_duplicates(subset="match_id")

print("Total Matches:", len(matches))

# Winning teams
wins = matches["match_won_by"].value_counts()

print(wins.head(10))

wins2 = matches["match_won_by"].value_counts()
print(wins2)

pom = df["player_of_match"].value_counts()
print(pom)
print(pom.head(10))

matches = df.drop_duplicates(subset="match_id")

pom = matches["player_of_match"].value_counts()

print("Player:", pom.idxmax())
print("Awards:", pom.max())

matches = df.drop_duplicates(subset="match_id")

toss_match_win = (matches["toss_winner"] == matches["match_won_by"]).sum()

print("Toss winner also won match:", toss_match_win)

matches_per_season=(
    df.groupby("season")
    .size()
)
print("matches_per_season")

matches = df.drop_duplicates(subset="match_id")
wins = matches["match_won_by"].value_counts().head(10)

wins.plot(kind="pie")

plt.title("Top 10 IPL Teams by Wins")
plt.xlabel("Team")
plt.ylabel("Wins")
plt.show()
df.to_csv("Output/cleaned_ipl_analysis.csv", index=False)