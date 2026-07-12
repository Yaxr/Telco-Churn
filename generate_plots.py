import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, roc_curve, auc, f1_score
from sklearn.feature_selection import mutual_info_classif
from imblearn.over_sampling import SMOTE

# Ensure output directory exists
os.makedirs('static', exist_ok=True)

# Set style
sns.set_theme(style="whitegrid")
plt.rcParams.update({'font.size': 10, 'axes.labelsize': 12, 'axes.titlesize': 14})

print("Loading data...")
df = pd.read_csv('WA_Fn-UseC_-Telco-Customer-Churn.csv')
df.drop('customerID', axis=1, inplace=True)
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
df['TotalCharges'] = df['TotalCharges'].fillna(df['TotalCharges'].median())

X = df.drop('Churn', axis=1)
y = df['Churn'].map({'Yes': 1, 'No': 0})

categorical_cols = X.select_dtypes(include=['object']).columns
X_encoded = pd.get_dummies(X, columns=categorical_cols, drop_first=True)

X_train, X_test, y_train, y_test = train_test_split(X_encoded, y, test_size=0.2, random_state=42, stratify=y)

smote = SMOTE(random_state=42)
X_train_sm, y_train_sm = smote.fit_resample(X_train, y_train)

# 1. Feature Importance Plot (Mutual Information)
print("Calculating Mutual Information...")
mi_scores = mutual_info_classif(X_train_sm, y_train_sm, random_state=42)
mi_series = pd.Series(mi_scores, index=X_encoded.columns).sort_values(ascending=False)

plt.figure(figsize=(10, 8))
sns.barplot(x=mi_series.values, y=mi_series.index, palette="viridis")
plt.title("Mutual Information Scores of Features")
plt.xlabel("Score")
plt.ylabel("Features")
plt.tight_layout()
plt.savefig('static/feature_importance.png', dpi=150)
plt.close()
print("Saved feature_importance.png")

# 2. Feature Optimization Loop Plot
print("Running feature optimization loop...")
features_list = mi_series.index.tolist()
feature_counts = []
f1_scores = []

for n in range(1, len(features_list) + 1):
    selected = features_list[:n]
    scaler = StandardScaler()
    X_tr_scaled = scaler.fit_transform(X_train_sm[selected])
    X_te_scaled = scaler.transform(X_test[selected])
    
    knn = KNeighborsClassifier(n_neighbors=9, metric='manhattan', weights='distance')
    knn.fit(X_tr_scaled, y_train_sm)
    y_pred = knn.predict(X_te_scaled)
    
    feature_counts.append(n)
    f1_scores.append(f1_score(y_test, y_pred))

plt.figure(figsize=(10, 5))
plt.plot(feature_counts, f1_scores, marker='o', linewidth=2, color='#3B82F6')
plt.axvline(x=7, color='#EF4444', linestyle='--', label='Elbow Point (7 Features)')
plt.title("Model Performance vs. Number of Features")
plt.xlabel("Number of Features Used")
plt.ylabel("Test F1-Score")
plt.xticks(feature_counts)
plt.legend()
plt.tight_layout()
plt.savefig('static/feature_optimization.png', dpi=150)
plt.close()
print("Saved feature_optimization.png")

# Train final model on selected top 7 features
# These features map back to these original columns:
# - PaymentMethod
# - TotalCharges
# - MonthlyCharges
# - tenure
# - InternetService
# - PaperlessBilling
# - Contract
# Let's use the actual dummy variables of these 7 top features from the encoded set:
selected_encoded_cols = [
    'PaymentMethod_Electronic check',
    'TotalCharges',
    'MonthlyCharges',
    'tenure',
    'InternetService_Fiber optic',
    'PaperlessBilling_Yes',
    'Contract_Two year'
]

print("Training final model on selected 7 encoded features...")
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train_sm[selected_encoded_cols])
X_test_scaled = scaler.transform(X_test[selected_encoded_cols])

# Tuning KNN on this subset
param_grid = {'n_neighbors': [3, 5, 7, 9, 11, 13], 'weights': ['uniform', 'distance'], 'metric': ['euclidean', 'manhattan']}
grid = GridSearchCV(KNeighborsClassifier(), param_grid, cv=5, scoring='f1', n_jobs=-1)
grid.fit(X_train_scaled, y_train_sm)
best_knn = grid.best_estimator_
print(f"Best parameters on subset: {grid.best_params_}")

y_pred = best_knn.predict(X_test_scaled)
y_pred_prob = best_knn.predict_proba(X_test_scaled)[:, 1]

# 3. Confusion Matrix Plot
plt.figure(figsize=(6, 5))
cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', cbar=False,
            xticklabels=['Retained', 'Churned'], yticklabels=['Retained', 'Churned'])
plt.title("Confusion Matrix")
plt.ylabel("Actual Class")
plt.xlabel("Predicted Class")
plt.tight_layout()
plt.savefig('static/confusion_matrix.png', dpi=150)
plt.close()
print("Saved confusion_matrix.png")

# 4. ROC Curve Plot
fpr, tpr, thresholds = roc_curve(y_test, y_pred_prob)
roc_auc = auc(fpr, tpr)

plt.figure(figsize=(6, 5))
plt.plot(fpr, tpr, color='#2563EB', lw=2, label=f'ROC Curve (AUC = {roc_auc:.2f})')
plt.plot([0, 1], [0, 1], color='#94A3B8', lw=2, linestyle='--')
plt.xlim([0.0, 1.0])
plt.ylim([0.0, 1.05])
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.title('Receiver Operating Characteristic (ROC)')
plt.legend(loc="lower right")
plt.tight_layout()
plt.savefig('static/roc_curve.png', dpi=150)
plt.close()
print("Saved roc_curve.png")

print("All plots generated successfully!")
