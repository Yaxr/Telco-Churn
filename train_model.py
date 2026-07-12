import pandas as pd
import numpy as np
import os
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report
from imblearn.over_sampling import SMOTE

def train_and_save_model(file_path, save_dir='models'):
    print("Loading data...")
    df = pd.read_csv(file_path)

    # Handle TotalCharges containing empty strings
    df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
    df['TotalCharges'] = df['TotalCharges'].fillna(df['TotalCharges'].median())

    # Map target to binary
    y = df['Churn'].map({'Yes': 1, 'No': 0})

    # Encode full features to easily slice out the top important ones
    X = df.drop(['customerID', 'Churn'], axis=1)
    categorical_cols = X.select_dtypes(include=['object']).columns
    X_encoded = pd.get_dummies(X, columns=categorical_cols, drop_first=True)

    # Top 7 features selected via Mutual Information Analysis
    selected_features = [
        'PaymentMethod_Electronic check',
        'TotalCharges',
        'MonthlyCharges',
        'tenure',
        'InternetService_Fiber optic',
        'PaperlessBilling_Yes',
        'Contract_Two year'
    ]
    
    X_selected = X_encoded[selected_features]

    print("Splitting data...")
    X_train, X_test, y_train, y_test = train_test_split(X_selected, y, test_size=0.2, random_state=42, stratify=y)

    print("Handling class imbalance with SMOTE...")
    smote = SMOTE(random_state=42)
    X_train_smote, y_train_smote = smote.fit_resample(X_train, y_train)

    print("Scaling features...")
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train_smote)
    X_test_scaled = scaler.transform(X_test)

    print("Training Tuned KNN Model on Selected Features...")
    # Best parameters obtained from grid search on the subset
    best_knn = KNeighborsClassifier(n_neighbors=13, metric='manhattan', weights='distance')
    best_knn.fit(X_train_scaled, y_train_smote)

    print("Evaluating Model...")
    y_pred = best_knn.predict(X_test_scaled)
    print("Accuracy:", accuracy_score(y_test, y_pred))
    print("\nClassification Report:\n", classification_report(y_test, y_pred))

    # Create models directory if it doesn't exist
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)

    print("Saving model, scaler, and features list...")
    joblib.dump(best_knn, os.path.join(save_dir, 'knn_model.pkl'))
    joblib.dump(scaler, os.path.join(save_dir, 'scaler.pkl'))
    joblib.dump(selected_features, os.path.join(save_dir, 'model_columns.pkl'))
    print("Training completed successfully!")

if __name__ == "__main__":
    file_path = "WA_Fn-UseC_-Telco-Customer-Churn.csv"
    train_and_save_model(file_path)
