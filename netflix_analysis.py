import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("cleaned_netflix_data.csv")

print(df.head())

print(df.shape)

print(df.columns)

print(df.info())

print(df.isnull().sum())

df["country"] = df["country"].fillna("Unknown")
df = df.dropna(subset=["date_added"])
print(df.isnull().sum())

print(df["type"].value_counts())
df["type"].value_counts().plot(kind="bar")
plt.title("Movies vs TV Shows")
plt.show()

print(df["country"].value_counts().head(10))
df["country"].value_counts().head(10).plot(kind="bar")
plt.title("Top 10 Countries on Netflix")
plt.show()

df["release_year"].value_counts().sort_index().plot(kind="line")
plt.title("Netflix Content Release Trend")
plt.show()

print(df["rating"].value_counts().head(10))
df["rating"].value_counts().head(10).plot(kind="bar")
plt.title("Most Common Netflix Ratings")
plt.show()

print(df["listed_in"].value_counts().head(10))
df["listed_in"].value_counts().head(10).plot(kind="bar")
plt.title("Top Genres on Netflix")
plt.show()

