import pandas as pd

df = pd.read_csv("anime-dataset-2023.csv")
df = df[["Name", "Score"]]
df = df[df != "UNKNOWN"]
df = df.dropna()
df["Score"] = df["Score"].astype(float)
df_mean = df["Score"].mean()
df["Name"] = df["Name"].str.lower()

##
df["Name"] = df["Name"].transform(
    lambda name: "".join([a if a.isalpha() or a.isdigit() else " " for a in name])
)
df["Name"] = df["Name"].str.split()
df = df.explode("Name").groupby("Name").mean() - df_mean
df = df.sort_values("Score", ascending=False)


print(df)
