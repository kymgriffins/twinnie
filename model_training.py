import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pickle
import json
from data_loader import load_data
from data_preprocessing import preprocess_data, SCALE_VARS
from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split, RandomizedSearchCV
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, precision_recall_fscore_support
from sklearn.preprocessing import MinMaxScaler
from sklearn.tree import DecisionTreeClassifier, plot_tree
from imblearn.over_sampling import SMOTE

# 1. Ingest raw data
raw_raw = load_data()
data, _ = preprocess_data()

# Features (X) and Target (y)
X = data.drop(columns=["Exited"])
y = data["Exited"]

# 2. Train/Test Split (Prevent Data Leakage)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Fit scaler only on training data (Prevent Scaling Leakage)
scaler = MinMaxScaler()
X_train[SCALE_VARS] = scaler.fit_transform(X_train[SCALE_VARS].astype(float))
X_test[SCALE_VARS] = scaler.transform(X_test[SCALE_VARS].astype(float))

# 4. Oversample minority class using SMOTE on training split only
smote = SMOTE(random_state=42)
X_train_resampled, y_train_resampled = smote.fit_resample(X_train, y_train)

# 5. Fit simple Decision Tree for explainability
dt = DecisionTreeClassifier(random_state=42, max_depth=3)
dt.fit(X_train_resampled, y_train_resampled)

dt_train_acc = accuracy_score(y_train_resampled, dt.predict(X_train_resampled))
dt_test_acc = accuracy_score(y_test, dt.predict(X_test))
print(f"Decision Tree - Training Accuracy: {dt_train_acc:.2f}, Testing Accuracy: {dt_test_acc:.2f}")

# Render Decision Tree with matplotlib (no graphviz system dependencies!)
try:
    plt.figure(figsize=(24, 12))
    plot_tree(
        dt,
        feature_names=X_train.columns,
        class_names=["Not Exited", "Exited"],
        filled=True,
        rounded=True,
        fontsize=10
    )
    plt.title("Interpretable Decision Tree (Max Depth = 3)", fontsize=20, fontweight='bold')
    plt.savefig("decision_tree.png", dpi=300, bbox_inches='tight')
    plt.close()
    print("Decision tree saved successfully as decision_tree.png")
except Exception as e:
    print(f"Skipping Decision Tree visualization: {e}")

# 6. Hyperparameter tuning with RandomizedSearchCV
param_grid = {
    "n_estimators": [100, 200, 300],
    "max_depth": [3, 5, 7, 10],
    "learning_rate": [0.01, 0.05, 0.1, 0.2],
    "subsample": [0.6, 0.8, 1.0],
    "colsample_bytree": [0.6, 0.8, 1.0],
    "gamma": [0, 1, 5],
    "reg_lambda": [1, 10, 50],
}
xgb_base = XGBClassifier(use_label_encoder=False, eval_metric='auc', random_state=42)

print("Tuning hyperparameters...")
random_search = RandomizedSearchCV(
    estimator=xgb_base,
    param_distributions=param_grid,
    n_iter=50,
    scoring="f1",
    cv=3,
    random_state=42,
    verbose=1,
    n_jobs=-1
)
random_search.fit(X_train_resampled, y_train_resampled)
best_params = random_search.best_params_
best_model = random_search.best_estimator_

# Predictions for evaluation
y_train_pred = best_model.predict(X_train_resampled)
y_test_pred = best_model.predict(X_test)

# Scale entire dataset X for final predictions and spreadsheet output (avoiding shape mismatch)
X_scaled = X.copy()
X_scaled[SCALE_VARS] = scaler.transform(X[SCALE_VARS].astype(float))
all_df_predict = best_model.predict(X_scaled)
all_df_predict_prob = best_model.predict_proba(X_scaled)

train_accuracy = accuracy_score(y_train_resampled, y_train_pred)
test_accuracy = accuracy_score(y_test, y_test_pred)
print(f"Tuned XGBoost Model - Training Accuracy: {train_accuracy:.2f}, Testing Accuracy: {test_accuracy:.2f}")

print("\nTuned XGBoost Model Classification Report (Test Set):")
print(classification_report(y_test, y_test_pred, target_names=["Not Exited", "Exited"]))

# Save Confusion Matrix plot (No data leakage, fitted and evaluated properly)
try:
    cm = confusion_matrix(y_test, y_test_pred)
    plt.figure(figsize=(8, 6))
    sns.heatmap(
        cm,
        xticklabels=["Not Exited", "Exited"],
        yticklabels=["Not Exited", "Exited"],
        annot=True,
        cmap="Blues",
        fmt='d',
        annot_kws={"size": 14}
    )
    plt.title("Confusion Matrix (Tuned XGBoost Model)", fontsize=14, fontweight='bold')
    plt.ylabel('True Label', fontsize=12)
    plt.xlabel('Predicted Label', fontsize=12)
    plt.savefig("confusion_matrix.png", dpi=300, bbox_inches='tight')
    plt.close()
    print("Confusion matrix saved successfully as confusion_matrix.png")
except Exception as e:
    print(f"Failed to generate confusion matrix plot: {e}")

# 7. Persist performance metrics to model_metrics.json
precision, recall, f1, _ = precision_recall_fscore_support(y_test, y_test_pred, average=None)
metrics = {
    "train_accuracy": float(train_accuracy),
    "test_accuracy": float(test_accuracy),
    "not_exited_precision": float(precision[0]),
    "not_exited_recall": float(recall[0]),
    "not_exited_f1": float(f1[0]),
    "exited_precision": float(precision[1]),
    "exited_recall": float(recall[1]),
    "exited_f1": float(f1[1]),
    "best_params": best_params
}
with open("model_metrics.json", "w") as f:
    json.dump(metrics, f, indent=4)

# 8. Export Feature Importance Scores
feature_importance = pd.DataFrame({
    "Feature": X_train.columns,
    "Importance": best_model.feature_importances_
}).sort_values(by="Importance", ascending=False)
feature_importance['Feature Importance Score'] = feature_importance['Importance'].round(4)
feature_importance.to_excel("feature_importance.xlsx", index=False)

# 9. Store predictions back into bank_churn_data.xlsx
raw_raw['Exited Prediction'] = all_df_predict
raw_raw['Exited Prediction Probability'] = all_df_predict_prob[:, 1]
raw_raw.to_excel("bank_churn_data.xlsx", index=False)

# 10. Persist Model and Scaler objects
with open('best_model.pkl', 'wb') as file:
    pickle.dump(best_model, file)
print("Model saved successfully!")

with open('scaler.pkl', 'wb') as file:
    pickle.dump(scaler, file)
print("Scaler saved successfully!")
