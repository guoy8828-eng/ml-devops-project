```markdown
# Model Provenance

## Data Lineage
1. **Raw Data** → Synthetic generation
2. **v1 Processing** → Basic normalization
3. **v2 Processing** → Outlier removal, balancing

## Model Training
- **Framework**: Scikit-learn 1.3+
- **Tracking**: MLflow
- **Environment**: Python 3.12

## Reproducibility
- Fixed random seeds
- Versioned datasets with DVC
- Logged hyperparameters and metrics