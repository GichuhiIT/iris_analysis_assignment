# iris_analysis.py

# -----------------------------
# Task 0: Import necessary libraries
# -----------------------------
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris

# Optional: improve plot aesthetics
sns.set(style="whitegrid")

# -----------------------------
# Task 1: Load and Explore the Dataset
# -----------------------------
iris_data = load_iris()
df = pd.DataFrame(iris_data.data, columns=iris_data.feature_names)
df['species'] = pd.Categorical.from_codes(iris_data.target, iris_data.target_names)

print("----- First 5 rows -----")
print(df.head())

print("\n----- Dataset Info -----")
print(df.info())

print("\n----- Missing Values -----")
print(df.isnull().sum())

# -----------------------------
# Task 2: Basic Data Analysis
# -----------------------------
print("\n----- Basic Statistics -----")
print(df.describe())

# Group by species and calculate mean
species_means = df.groupby('species').mean()
print("\n----- Mean per Species -----")
print(species_means)

# -----------------------------
# Task 3: Data Visualization
# -----------------------------

# 1️⃣ Line Chart: Sepal Length trend per species
plt.figure(figsize=(8,5))
for species in df['species'].unique():
    subset = df[df['species']==species]
    plt.plot(subset.index, subset['sepal length (cm)'], marker='o', label=species)
plt.title("Sepal Length Trend by Species")
plt.xlabel("Sample Index")
plt.ylabel("Sepal Length (cm)")
plt.legend()
plt.show()

# 2️⃣ Bar Chart: Average Petal Length per Species
plt.figure(figsize=(6,4))
sns.barplot(x=species_means.index, y=species_means['petal length (cm)'])
plt.title("Average Petal Length per Species")
plt.xlabel("Species")
plt.ylabel("Petal Length (cm)")
plt.show()

# 3️⃣ Histogram: Distribution of Sepal Width
plt.figure(figsize=(6,4))
plt.hist(df['sepal width (cm)'], bins=10, color='skyblue', edgecolor='black')
plt.title("Distribution of Sepal Width")
plt.xlabel("Sepal Width (cm)")
plt.ylabel("Frequency")
plt.show()

# 4️⃣ Scatter Plot: Sepal Length vs Petal Length
plt.figure(figsize=(6,4))
sns.scatterplot(data=df, x='sepal length (cm)', y='petal length (cm)', hue='species', palette='Set1')
plt.title("Sepal Length vs Petal Length")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Petal Length (cm)")
plt.show()

# -----------------------------
# Optional Observations
# -----------------------------
print("\nObservations:")
print("- Setosa has the smallest petals and sepals.")
print("- Virginica has the largest petals and sepals.")
print("- Versicolor is in between.")
print("- Petal length is a strong feature to separate species visually in scatter plots.")
