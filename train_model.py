import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score
import joblib
import mlflow
import mlflow.sklearn

# Set MLFlow experiment name
mlflow.set_experiment("Loan_Approval_Prediction")

with mlflow.start_run():

    # Load dataset
    df = pd.read_csv("loan_data.csv")

    # Fill missing values
    df = df.ffill()

    # Encode categorical columns
    le = LabelEncoder()
    columns = ['Gender','Married','Education',
               'Self_Employed','Property_Area','Loan_Status']
    for col in columns:
        df[col] = le.fit_transform(df[col])

    # Features and target
    X = df[['Gender','Married','Education','ApplicantIncome',
            'CoapplicantIncome','LoanAmount','Loan_Amount_Term',
            'Credit_History','Property_Area']]
    y = df['Loan_Status']

    # Split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42)

    # Train model
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    # Evaluate
    accuracy = accuracy_score(y_test, model.predict(X_test))
    print(f"Model Accuracy: {accuracy:.4f}")

    # Log parameters and metrics to MLFlow
    mlflow.log_param("n_estimators", 100)
    mlflow.log_param("test_size", 0.2)
    mlflow.log_metric("accuracy", accuracy)

    # Log model to MLFlow
    mlflow.sklearn.log_model(model, "loan_model")

    # Save model locally too
    joblib.dump(model, "loan_model.pkl")
    print("Model Trained and Logged to MLFlow Successfully")