# Data Versioning Documentation

## Data Source
- **Source**: Synthetic dataset generated for demonstration purposes
- **Generation**: Created using numpy random functions with fixed seeds

## Dataset Versions

### Version 1 (v1)
- **Commit Hash**: `initial_commit`
- **File**: `data/raw/dataset_v1.csv`
- **Size**: 1000 samples
- **Features**: 3 numerical features, 1 binary target
- **Characteristics**: 
  - Normal distribution (mean=0, std=1)
  - Random target distribution

### Version 2 (v2) 
- **Commit Hash**: `data_improvement`
- **File**: `data/raw/dataset_v2.csv`
- **Size**: ~1200 samples (after outlier removal)
- **Improvements**:
  - Adjusted feature distributions for better separation
  - Balanced class distribution (40% class 0, 60% class 1)
  - Removed outliers (|feature| < 3)
  - Increased sample size

## Data Provenance
- All datasets are tracked with DVC
- Raw data is stored in Azure Blob Storage
- Git only stores .dvc pointer files