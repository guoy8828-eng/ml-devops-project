# ML Experiments Summary

## Production Model Selection

**Selected Model**: Improved RandomForest (Run: improved_model)

**Reason for Selection**:
- Higher accuracy (0.85 vs 0.82 in baseline)
- Better F1 score (0.85 vs 0.82 in baseline)
- More robust hyperparameters (200 estimators, depth=15)

## Key Metrics

### Optimized Metric: F1 Score
- **Why F1 Score**: Provides balanced measure of precision and recall
- **Importance**: Critical for imbalanced classification tasks
- **Target**: > 0.80

### Experiment Results

| Model | Accuracy | F1 Score | Parameters |
|-------|----------|----------|------------|
| Baseline | 0.82 | 0.82 | n_est=100, depth=10 |
| Improved | 0.85 | 0.85 | n_est=200, depth=15 |

## Next Steps
- Experiment with different algorithms (XGBoost, SVM)
- Hyperparameter tuning with Optuna
- Feature engineering improvements