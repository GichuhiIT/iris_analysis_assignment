# Iris Dataset Analysis Assignment

## Overview
This repository contains a Python script that loads, analyzes, and visualizes the classic Iris dataset using **Pandas**, **Matplotlib**, **Seaborn**, and **scikit-learn**. The script demonstrates data exploration, basic statistical analysis, and four types of visualizations.

---

## Files
- `iris_analysis.py` – Python script performing the entire analysis:
  - Data loading and inspection
  - Summary statistics
  - Grouped analysis by species
  - Four visualizations:
    1. Line chart (Sepal length trend per species)
    2. Bar chart (Average petal length per species)
    3. Histogram (Distribution of sepal width)
    4. Scatter plot (Sepal length vs petal length)

---

## Libraries Used
- `pandas` – for data handling and analysis
- `matplotlib` – for plotting
- `seaborn` – for enhanced visualizations
- `scikit-learn` – for accessing the Iris dataset

---

## How to Run
1. Ensure Python is installed.
2. Create a virtual environment (optional but recommended):

```bash
python -m venv .venv
```
3. Activate the virtual environment:
Windows:
```bash
.\.venv\Scripts\activate
```
   macOS/Linux:
   ```bash
   source .venv/bin/activate
   ```
5. Install required packages:
  ```bash
  pip install pandas matplotlib seaborn scikit-learn
  ```
7. Run the script:
```bash
Run the script:
```

### Observations & Conclusions
- Petal length is the most effective feature to distinguish species visually.
- Setosa is clearly separated from Versicolor and Virginica in line and scatter plots.
- Sepal width alone does not clearly separate all species.
- Visualizations like bar charts and scatter plots help identify patterns and relationships among numerical features.

Author
David Gichuhi Muriu
