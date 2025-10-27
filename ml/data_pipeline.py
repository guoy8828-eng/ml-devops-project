import pandas as pd
import numpy as np
import os


def create_sample_data_v1():
    """Create version 1 of sample dataset"""
    np.random.seed(42)
    data = {
        "feature1": np.random.normal(0, 1, 1000),
        "feature2": np.random.normal(0, 1, 1000),
        "feature3": np.random.normal(0, 1, 1000),
        "target": np.random.randint(0, 2, 1000),
    }
    df = pd.DataFrame(data)
    os.makedirs("data/raw", exist_ok=True)
    df.to_csv("data/raw/dataset_v1.csv", index=False)
    return df


def create_sample_data_v2():
    """Create improved version 2 of dataset"""
    np.random.seed(42)
    # Enhanced dataset with better feature engineering
    data = {
        "feature1": np.random.normal(0.5, 1.2, 1200),  # Changed distribution
        "feature2": np.random.normal(-0.5, 0.8, 1200),  # Changed distribution
        "feature3": np.random.normal(0.2, 1.0, 1200),  # Changed distribution
        "target": np.random.choice([0, 1], 1200, p=[0.4, 0.6]),  # Balanced classes
    }
    df = pd.DataFrame(data)

    # Remove outliers (simplified)
    df = df[(np.abs(df["feature1"]) < 3) & (np.abs(df["feature2"]) < 3)]

    os.makedirs("data/raw", exist_ok=True)
    df.to_csv("data/raw/dataset_v2.csv", index=False)
    return df


if __name__ == "__main__":
    create_sample_data_v1()
    create_sample_data_v2()
