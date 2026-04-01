"""Complete solution for The Movie Explorer"""

import ast
import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset.
df_movies = pd.read_csv("tmdb_5000_movies.csv")

# Display the first rows and the main structure of the dataset.
print(df_movies.head())
df_movies.info()

# Keep only the columns needed for the analysis.
columns_to_use = [
    "title",
    "genres",
    "release_date",
    "vote_average",
    "budget",
    "revenue",
    "popularity"
]
df_movies = df_movies[columns_to_use].copy()

# Convert the release date to datetime format.
df_movies["release_date"] = pd.to_datetime(
    df_movies["release_date"],
    errors="coerce"
)

# Extract the release year.
df_movies["release_year"] = df_movies["release_date"].dt.year

# Replace unrealistic zero values for budget and revenue with missing values.
df_movies["budget"] = df_movies["budget"].replace(0, pd.NA)
df_movies["revenue"] = df_movies["revenue"].replace(0, pd.NA)

# Convert numerical columns explicitly to numeric type if needed.
df_movies["vote_average"] = pd.to_numeric(df_movies["vote_average"], errors="coerce")
df_movies["budget"] = pd.to_numeric(df_movies["budget"], errors="coerce")
df_movies["revenue"] = pd.to_numeric(df_movies["revenue"], errors="coerce")
df_movies["popularity"] = pd.to_numeric(df_movies["popularity"], errors="coerce")

# Parse the genre column.
# Each entry contains a list of dictionaries stored as text.
def extract_genre_names(text):
    """
    Convert the textual representation of the genres field
    into a list of genre names.
    """
    if pd.isna(text) or text == "[]":
        return []

    try:
        values = ast.literal_eval(text)
        return [item["name"] for item in values if "name" in item]
    except (ValueError, SyntaxError, TypeError):
        return []

df_movies["genres_list"] = df_movies["genres"].apply(extract_genre_names)

# Display missing values after the main cleaning steps.
print("\nMissing values by column:")
print(df_movies.isnull().sum())

# Display descriptive statistics for the numerical columns.
print("\nDescriptive statistics:")
print(df_movies[["vote_average", "budget", "revenue", "popularity"]].describe())

# ------------------------------------------------------------
# Analysis 1: Number of movies by genre
# ------------------------------------------------------------
genre_counts = (
    df_movies["genres_list"]
    .explode()
    .dropna()
    .value_counts()
    .head(10)
)

print("\nTop 10 genres:")
print(genre_counts)

# ------------------------------------------------------------
# Analysis 2: Average movie rating by release year
# ------------------------------------------------------------
yearly_rating = (
    df_movies.dropna(subset=["release_year", "vote_average"])
    .groupby("release_year")["vote_average"]
    .mean()
)

print("\nAverage rating by release year:")
print(yearly_rating.tail(10))

# ------------------------------------------------------------
# Analysis 3: Relationship between budget and revenue
# ------------------------------------------------------------
financial_data = df_movies.dropna(subset=["budget", "revenue"]).copy()

print("\nSample of cleaned financial data:")
print(financial_data[["title", "budget", "revenue"]].head())

# ------------------------------------------------------------
# Visualization 1: Bar chart of the most frequent genres
# ------------------------------------------------------------
plt.figure(figsize=(10, 6))
plt.bar(genre_counts.index, genre_counts.values)
plt.title("Top 10 Movie Genres")
plt.xlabel("Genre")
plt.ylabel("Number of Movies")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("movie_genres.png", dpi=300)
plt.show()

# ------------------------------------------------------------
# Visualization 2: Average movie rating over time
# ------------------------------------------------------------
plt.figure(figsize=(11, 6))
yearly_rating.loc[1980:].plot(linewidth=2)
plt.title("Average Movie Rating Over the Years")
plt.xlabel("Year")
plt.ylabel("Average Rating")
plt.tight_layout()
plt.savefig("movie_average_rating.png", dpi=300)
plt.show()

# ------------------------------------------------------------
# Visualization 3: Budget versus revenue
# ------------------------------------------------------------
plt.figure(figsize=(10, 6))
plt.scatter(
    financial_data["budget"],
    financial_data["revenue"],
    alpha=0.5
)
plt.title("Budget versus Revenue")
plt.xlabel("Budget")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("movie_budget_revenue.png", dpi=300)
plt.show()
