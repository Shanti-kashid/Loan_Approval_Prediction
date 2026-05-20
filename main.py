from fastapi import FastAPI
from pydantic import BaseModel
import mysql.connector
import joblib

# Load trained ML model
model = joblib.load("loan_model.pkl")

# Create FastAPI app
app = FastAPI()

# Connect MySQL database
db = mysql.connector.connect(
    host="host.docker.internal",
    user="root",
    password="student",
    database="loan_db"
)

cursor = db.cursor()

# Input structure
class LoanInput(BaseModel):
    Gender: int
    Married: int
    Education: int
    ApplicantIncome: float
    CoapplicantIncome: float
    LoanAmount: float
    Loan_Amount_Term: float
    Credit_History: float
    Property_Area: int

# Home API
@app.get("/")
def home():
    return {"message": "Loan Prediction API Running"}

# Prediction API
@app.post("/predict")
def predict(data: LoanInput):

    features = [[
        data.Gender,
        data.Married,
        data.Education,
        data.ApplicantIncome,
        data.CoapplicantIncome,
        data.LoanAmount,
        data.Loan_Amount_Term,
        data.Credit_History,
        data.Property_Area
    ]]

    # Predict
    prediction = model.predict(features)[0]

    result = "Approved" if prediction == 1 else "Rejected"

    # Store prediction in database
    query = """
    INSERT INTO predictions
    (applicant_income, loan_amount, credit_history, prediction)
    VALUES (%s, %s, %s, %s)
    """

    values = (
        data.ApplicantIncome,
        data.LoanAmount,
        data.Credit_History,
        result
    )

    cursor.execute(query, values)
    db.commit()

    return {"Loan Status": result}