import pandas as pd

df = pd.read_csv("anime-dataset-2023.csv")
df = df[["Score", "Genres"]]
df = df[df != "UNKNOWN"]
df["Score"] = df["Score"].astype(float)
df = df.dropna()
df["Genres"] = df["Genres"].str.split(", ")
df = df.explode("Genres")
ans = df.groupby("Genres")["Score"].mean().sort_values(ascending=False)
print(ans)
