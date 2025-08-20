# Basic Descriptive Statistics on Dataset

This project demonstrates how to calculate and analyze descriptive statistics using Python and Pandas on popular datasets.

## 📋 Objective

- Load small datasets (iris, tips, Titanic from seaborn)
- Calculate descriptive statistics: mean, median, min, max, standard deviation
- Identify missing values using `isnull().sum()`

## 🛠️ Tools Used

- **Python**: Core programming language
- **Pandas**: Data manipulation and analysis
- **Seaborn**: Dataset loading and visualization
- **NumPy**: Numerical computations
- **Matplotlib**: Basic plotting support

## 🔑 Key Concepts Covered

- `describe()` method for comprehensive statistics
- Individual statistical measures: `mean()`, `std()`, `min()`, `max()`, `median()`
- Missing value detection with `isnull().sum()`
- Categorical data analysis
- Multi-dataset comparison

## 🚀 Getting Started

### Prerequisites

Install the required packages:

```bash
pip install -r requirements.txt
```

### Running the Analysis

Execute the main analysis script:

```bash
python descriptive_stats_analysis.py
```

## 📊 What the Script Does

1. **Loads Multiple Datasets**: Iris, Tips, and Titanic datasets from seaborn
2. **Dataset Overview**: Shows shape, columns, and data types
3. **Missing Values Analysis**: Identifies and quantifies missing data
4. **Comprehensive Statistics**: Uses `describe()` for full statistical summary
5. **Individual Measures**: Calculates specific statistics for each numeric column
6. **Categorical Analysis**: Summarizes non-numeric data
7. **Summary Comparison**: Compares all datasets side-by-side

## 📈 Output Features

- ✅ Complete statistical summaries
- 🔍 Missing value detection and percentages
- 📋 Categorical data insights
- 📊 Multi-dataset comparison table
- 💡 Key takeaways and insights

## 🎯 Learning Outcomes

After running this analysis, you'll understand:
- How to use pandas for descriptive statistics
- Different ways to calculate statistical measures
- How to handle missing data
- Best practices for exploratory data analysis
