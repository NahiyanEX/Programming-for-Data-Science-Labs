import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import RobustScaler
from sklearn.metrics import classification_report

# Load dataset
df = pd.read_csv("telecom_churn.csv")
X = df.drop('Churn', axis=1)
y = df['Churn']

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# --- TASK 1: BASELINE MODEL ---
print("--- BASELINE MODEL ---")
base_model = LogisticRegression(max_iter=1000)
base_model.fit(X_train, y_train)
y_pred_base = base_model.predict(X_test)
print(classification_report(y_test, y_pred_base))

# --- TASK 2 & 3: PREPROCESSING & IMPROVED MODEL ---
print("\n--- IMPROVED MODEL ---")
scaler = RobustScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

imp_model = LogisticRegression(max_iter=1000, class_weight='balanced')
imp_model.fit(X_train_scaled, y_train)
y_pred_imp = imp_model.predict(X_test_scaled)
print(classification_report(y_test, y_pred_imp))
