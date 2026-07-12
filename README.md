# 📡 Telco Customer Churn Prediction - Optimized KNN Project

This project predicts whether a customer will churn (leave the telecommunications service) based on key risk drivers. It is built using the **K-Nearest Neighbors (KNN)** machine learning algorithm, and optimized via feature selection.

## 🏆 Standout Portfolio Features

- **Scientific Feature Selection (Mutual Information)**: Instead of feeding all 30 encoded features into KNN, we analyzed the Mutual Information scores and evaluated mod
els incrementally. We identified that **7 key features** achieve the optimal balance of complexity and performance.
- **Improved Generalization**: Reducing features resolved the *Curse of Dimensionality* for KNN, increasing overall accuracy from **72.1% to 74.0%** and improving the Churn F1-Score from **0.55 to 0.57**.
- **Addressing Real-world Data Imbalance**: Applied **SMOTE** (Synthetic Minority Over-sampling Technique) to ensure the model makes robust predictions for minority churn classes.
- **Interactive Production App**: A clean **Streamlit Dashboard** that features:
  - Churn prediction with real-time probability progress bars.
  - Interactive "Feature Selection & Metrics" tab showing training graphs directly in the UI.
  - Dynamic business recommendations based on user inputs.

---

## 🗂️ Project Structure

- `notebook.ipynb`: Jupyter notebook detailing the end-to-end DS lifecycle: EDA, Preprocessing (SMOTE, Scaling), Mutual Information calculations, Elbow-point visualization, and Final Model metrics.
- `train_model.py`: Script that trains the final optimized KNN model on the 7 selected features and exports it to the `models/` directory.
- `generate_plots.py`: Utility script that generates analysis plots (Feature Importance, Optimization Curve, Confusion Matrix, and ROC Curve) and saves them in the `static/` directory for the Streamlit UI.
- `app.py`: Streamlit app script.
- `models/`: Contains the exported trained model (`knn_model.pkl`), scaler (`scaler.pkl`), and selected column names (`model_columns.pkl`).
- `static/`: Contains evaluation and selection plots.

---

## 🚀 How to Run Locally

1. **Install Dependencies:**
   Ensure you have Python installed, then run:
   ```bash
   pip install -r requirements.txt
   ```

2. **Generate Plots and Train the Model:**
   ```bash
   python generate_plots.py
   python train_model.py
   ```

3. **Launch the Streamlit App:**
   ```bash
   streamlit run app.py
   ```
   This will open the dashboard in your web browser. You can click on the second tab inside the app to inspect the feature selection graphs!

---

## 📊 Feature Selection Insights

Our Mutual Information analysis revealed that the 7 features that actually drive customer churn predictions are:
1. **Contract Type** (Specifically if it is a two-year contract, which acts as a powerful anchor of stability)
2. **Tenure** (Total months as customer)
3. **Monthly Charges** 
4. **Total Charges**
5. **Internet Service Type** (Fiber optic service has a surprisingly high correlation with churn)
6. **Payment Method** (Electronic check payment method correlates with high churn)
7. **Paperless Billing** (Yes/No)
