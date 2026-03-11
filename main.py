import pandas as pd
import pickle


#  Load Model & Threshold

def load_model():
    with open("model_d.pkl", "rb") as f:
        model = pickle.load(f)
    return model

def load_threshold():
    with open("threshold.pkl", "rb") as f:
        threshold = pickle.load(f)
    return threshold


#  Feature Engineering 

def feature_engg(df):
    df["LoanToIncome"]           = df["LoanAmount"] / (df["Income"] + 1)
    df["MonthlyPaymentEstimate"] = df["LoanAmount"] / (df["LoanTerm"] + 1)
    df["PaymentToIncomeRatio"]   = df["MonthlyPaymentEstimate"] / ((df["Income"] / 12) + 1)
    df["RiskScore"]              = df["InterestRate"] / (df["CreditScore"] + 1) * 1000
    df["FinancialStress"]        = df["DTIRatio"] * df["LoanToIncome"]
    df["EmploymentStability"]    = df["MonthsEmployed"] / (df["LoanTerm"] + 1)
    df["CreditPressure"]         = df["LoanAmount"] / (df["CreditScore"] * df["NumCreditLines"] + 1)
    return df


#  Prediction Logic
def predict(Age, Income, LoanAmount, CreditScore,
            MonthsEmployed, NumCreditLines,
            InterestRate, LoanTerm, DTIRatio):

    model          = load_model()
    best_threshold = load_threshold()

    # Build  dataframe from 9 inputs
    input_df = pd.DataFrame([{
        "Age":            Age,
        "Income":         Income,
        "LoanAmount":     LoanAmount,
        "CreditScore":    CreditScore,
        "MonthsEmployed": MonthsEmployed,
        "NumCreditLines": NumCreditLines,
        "InterestRate":   InterestRate,
        "LoanTerm":       LoanTerm,
        "DTIRatio":       DTIRatio
    }])

    # Auto-calculate all 7 engineered features
    input_df = feature_engg(input_df)

    # Reorder columns exactly as training
    input_df = input_df[[
        "Age", "Income", "LoanAmount", "CreditScore", "MonthsEmployed",
        "NumCreditLines", "InterestRate", "LoanTerm", "DTIRatio",
        "LoanToIncome", "MonthlyPaymentEstimate", "PaymentToIncomeRatio",
        "RiskScore", "FinancialStress", "EmploymentStability", "CreditPressure"
    ]]

    # Step 4 — Predict probabilities
    prob         = model.predict_proba(input_df)[0]
    default_prob = prob[1]
    no_def_prob  = prob[0]

    # Step 5 — Apply threshold and return result
    is_default = default_prob >= best_threshold

    return {
        "is_default":   is_default,
        "default_prob": default_prob,
        "no_def_prob":  no_def_prob,
        "engineered": {
            "LoanToIncome":           input_df["LoanToIncome"].values[0],
            "MonthlyPaymentEstimate": input_df["MonthlyPaymentEstimate"].values[0],
            "PaymentToIncomeRatio":   input_df["PaymentToIncomeRatio"].values[0],
            "RiskScore":              input_df["RiskScore"].values[0],
            "FinancialStress":        input_df["FinancialStress"].values[0],
            "EmploymentStability":    input_df["EmploymentStability"].values[0],
            "CreditPressure":         input_df["CreditPressure"].values[0],
        }
    }