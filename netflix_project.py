import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("netflix_titles.csv")


movies = df[df["type"] == "Movie"].copy()

valid_ratings = ["G","PG","PG-13","R","NC-17","TV-Y","TV-Y7","TV-Y7-FV","TV-G","TV-PG","TV-14","TV-MA","Not Rated"]
movies = movies[movies["rating"].isin(valid_ratings)]

movies["duration_min"] = movies["duration"].str.replace(" min", "")
movies["duration_min"] = movies["duration_min"].fillna(0).astype(int)

movies["is_long"] = movies["duration_min"] > 120

duration_avg = movies["duration_min"].mean()
# print(duration_avg)

counts = movies["is_long"].value_counts()

percentage = movies["is_long"].value_counts(normalize=True) * 100

result = pd.concat([counts, percentage], axis=1)
result.columns = ["counts", "percentage"]

# print(result)

avg_duration_by_rating = movies.groupby("rating")["duration_min"].mean().reset_index()
print(avg_duration_by_rating)
sns.boxplot(x="rating", y="duration_min", data = movies)
plt.show()

percentage_long_movies_per_rating = movies.groupby("rating")["is_long"].mean()* 100
# print(percentage_long_movies_per_rating.round(2))

duration_over_time = movies.groupby("release_year")["duration_min"].mean().reset_index()
# print(duration_over_time)

sns.lineplot(x="release_year", y="duration_min", data = duration_over_time)
plt.xticks(rotation=45)

# plt.show()

top_countries = movies["country"].value_counts().head(10).index

filtered = movies[movies["country"].isin(top_countries)]

movies_by_country = filtered.groupby("country")["duration_min"].mean().reset_index()
# print(movies_by_country)

plt.figure(figsize=(12,6))
sns.barplot(x = "country", y = "duration_min", data= movies_by_country)

plt.xticks(rotation = 45)
# plt.show()


# =========================
# FINAL INSIGHTS
# =========================

# 1. Average movie duration shows a downward trend after the 2000s,
# suggesting a shift toward shorter content and changing audience preferences.

# 2. Movies produced in Asian countries (e.g., India, Indonesia) tend to have
# longer durations compared to Western and African countries, possibly reflecting
# differences in storytelling styles.

# 3. Movie duration varies significantly across rating categories. Mature-rated
# content (R, TV-14) tends to be longer and more variable, while children's content
# (TV-Y, TV-Y7) is shorter and more consistent.

# 4. A relatively small percentage of movies exceed 120 minutes, indicating that
# most content follows shorter formats.

# 5. Some anomalies (e.g., "74 min" appearing as a rating) highlight data quality issues.

