#  Netflix Movies Duration Analysis

##  Objective

The goal of this project is to analyze movie durations in the Netflix dataset and uncover patterns based on time, ratings, and countries. The analysis focuses on understanding how movie length varies across different factors and identifying trends in viewer preferences.

---

##  Dataset

The dataset used contains information about Netflix titles, including:

* Title
* Type (Movie/TV Show)
* Duration
* Rating
* Country
* Release Year

Only **movies** were selected for this analysis.

---

##  Tools & Libraries Used

* Python
* Pandas
* Matplotlib
* Seaborn

---

##  Key Steps Performed

### 1. Data Cleaning

* Filtered dataset to include only movies
* Extracted numerical values from the `duration` column
* Removed invalid entries in the `rating` column (e.g., incorrect values like "74 min")

### 2. Feature Engineering

* Created `duration_min` column (numeric duration)
* Created `is_long` column to classify movies longer than 120 minutes

### 3. Exploratory Data Analysis

* Calculated average movie duration
* Analyzed proportion of long vs short movies
* Compared durations across ratings
* Studied trends over time
* Analyzed duration differences across countries

### 4. Visualization

* Boxplot for duration distribution by rating
* Line plot for duration trend over time
* Bar plot for average duration by country

---

##  Key Insights

* Movie durations show a **declining trend after the 2000s**, suggesting a shift toward shorter content and changing audience preferences.

* Movies produced in **Asian countries (e.g., India, Indonesia)** tend to have longer durations compared to Western and African countries, reflecting differences in storytelling styles.

* Movie duration varies significantly across **rating categories**:

  * Mature content (R, TV-14) tends to be longer and more variable
  * Children's content (TV-Y, TV-Y7) is shorter and more consistent

* A relatively smaller percentage of movies exceed **120 minutes**, indicating that most movies follow shorter formats.

* Data quality issues were identified, such as incorrect values in the rating column (e.g., "74 min"), which were cleaned during preprocessing.

---

##  Limitations

* Some entries contain **multiple countries**, which may affect country-based analysis
* Dataset may contain missing or inconsistent values
* Analysis is limited to available data and may not represent all global trends

---

##  Future Improvements

* Perform deeper analysis using genres
* Apply machine learning models to predict movie duration
* Improve handling of multi-country data
* Expand analysis to include TV shows

---

##  Project Structure

```
project/
│
├── netflix_analysis.py
├── netflix_titles.csv
└── README.md
```

---

##  Conclusion

This project demonstrates how data analysis can uncover meaningful patterns in entertainment content. It highlights trends in movie duration and provides insights into how storytelling varies across regions, time, and audience categories.

---
# netflix_project
