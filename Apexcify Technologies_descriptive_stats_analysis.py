"""
Basic Descriptive Statistics Analysis on Dataset
===============================================

This script demonstrates how to calculate descriptive statistics using pandas
on popular datasets (iris, tips, Titanic) from seaborn.

Key Concepts Covered:
- Loading datasets
- describe() method
- Individual statistical measures (mean, median, min, max, std)
- Missing value detection using isnull().sum()
"""

import pandas as pd
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt

def load_datasets():
    """Load multiple datasets for analysis"""
    datasets = {
        'iris': sns.load_dataset('iris'),
        'tips': sns.load_dataset('tips'),
        'titanic': sns.load_dataset('titanic')
    }
    return datasets

def analyze_dataset(df, dataset_name):
    """
    Perform comprehensive descriptive statistics analysis on a dataset
    
    Parameters:
    df (DataFrame): The dataset to analyze
    dataset_name (str): Name of the dataset for display purposes
    """
    print(f"\n{'='*60}")
    print(f"DESCRIPTIVE STATISTICS ANALYSIS: {dataset_name.upper()}")
    print(f"{'='*60}")
    
    # Basic dataset information
    print(f"\n[DATASET OVERVIEW]")
    print(f"Shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    print(f"Data types:\n{df.dtypes}")
    
    # Missing values analysis
    print(f"\n[MISSING VALUES ANALYSIS]")
    missing_values = df.isnull().sum()
    print(missing_values)
    
    if missing_values.sum() > 0:
        print(f"\nTotal missing values: {missing_values.sum()}")
        print(f"Percentage of missing values:")
        missing_percentage = (missing_values / len(df)) * 100
        for col, pct in missing_percentage.items():
            if pct > 0:
                print(f"  {col}: {pct:.2f}%")
    else:
        print("*** No missing values found! ***")
    
    # Comprehensive descriptive statistics using describe()
    print(f"\n[COMPREHENSIVE DESCRIPTIVE STATISTICS - describe()]")
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    if len(numeric_cols) > 0:
        print(df[numeric_cols].describe())
    else:
        print("No numeric columns found for statistical analysis.")
        return
    
    # Individual statistical measures
    print(f"\n[INDIVIDUAL STATISTICAL MEASURES]")
    for col in numeric_cols:
        print(f"\n{col}:")
        print(f"  Mean: {df[col].mean():.4f}")
        print(f"  Median: {df[col].median():.4f}")
        print(f"  Min: {df[col].min():.4f}")
        print(f"  Max: {df[col].max():.4f}")
        print(f"  Standard Deviation: {df[col].std():.4f}")
        print(f"  Variance: {df[col].var():.4f}")
        print(f"  25th Percentile: {df[col].quantile(0.25):.4f}")
        print(f"  75th Percentile: {df[col].quantile(0.75):.4f}")
    
    # Categorical data analysis (if present)
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns
    if len(categorical_cols) > 0:
        print(f"\n[CATEGORICAL DATA SUMMARY]")
        for col in categorical_cols:
            print(f"\n{col}:")
            print(f"  Unique values: {df[col].nunique()}")
            print(f"  Most frequent: {df[col].mode().iloc[0] if not df[col].mode().empty else 'N/A'}")
            print(f"  Value counts:")
            print(df[col].value_counts().head())

def create_summary_report(datasets):
    """Create a summary comparison across all datasets"""
    print(f"\n{'='*60}")
    print("SUMMARY COMPARISON ACROSS DATASETS")
    print(f"{'='*60}")
    
    summary_data = []
    for name, df in datasets.items():
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        summary_data.append({
            'Dataset': name.title(),
            'Rows': df.shape[0],
            'Columns': df.shape[1],
            'Numeric Columns': len(numeric_cols),
            'Missing Values': df.isnull().sum().sum(),
            'Missing %': f"{(df.isnull().sum().sum() / (df.shape[0] * df.shape[1])) * 100:.2f}%"
        })
    
    summary_df = pd.DataFrame(summary_data)
    print(summary_df.to_string(index=False))

def main():
    """Main function to run the descriptive statistics analysis"""
    print("*** Starting Basic Descriptive Statistics Analysis ***")
    print("Loading datasets from seaborn...")
    
    try:
        # Load datasets
        datasets = load_datasets()
        
        # Analyze each dataset
        for name, df in datasets.items():
            analyze_dataset(df, name)
        
        # Create summary report
        create_summary_report(datasets)
        
        print(f"\n*** Analysis completed successfully! ***")
        print(f"\n[KEY TAKEAWAYS]")
        print("- Used pandas describe() for comprehensive statistics")
        print("- Calculated individual measures: mean, median, min, max, std")
        print("- Checked for missing values using isnull().sum()")
        print("- Analyzed both numeric and categorical data")
        
    except Exception as e:
        print(f"*** Error occurred: {str(e)} ***")
        print("Make sure you have pandas, seaborn, and matplotlib installed.")

if __name__ == "__main__":
    main()
