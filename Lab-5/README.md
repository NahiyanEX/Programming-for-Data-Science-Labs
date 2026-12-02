Model Used: Logistic Regression (logistic_regression.py)

Comparison:
The baseline model struggled to identify churners (Recall: 0.18, F1-score: 0.26) because of the 14.49% class imbalance in the dataset.

Preprocessing Applied:

1. RobustScaler: To handle the high-end outliers identified in the EDA.
2. class_weight='balanced': To force the model to pay attention to the minority class.

Result:
As seen in the output, applying preprocessing significantly improved the model's ability to catch churners (Recall increased to 0.74, F1-score to 0.47), making it much more useful for the business.