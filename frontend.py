import streamlit as st
from main import predict

st.set_page_config(
    page_title="Bank Loan Default Predictor",
    page_icon="🏦",
    layout="centered"
)

st.title("🏦 Bank Loan Default Predictor")
st.markdown("Fill in the customer details below to predict whether they will **default** on their loan.")
st.divider()



st.subheader("📋 Customer Information")

col1, col2 = st.columns(2)

with col1:
    Age            = st.number_input("Age",               min_value=18,   max_value=100)
    Income         = st.number_input("Annual Income LPA(₹)", min_value=1,    max_value=10000000)
    LoanAmount     = st.number_input("Loan Amount (₹)",   min_value=0,    max_value=500000000)
    CreditScore    = st.number_input("Credit Score",      min_value=300,  max_value=900)
    MonthsEmployed = st.number_input("Months Employed (Months)",   min_value=0,    max_value=600)

with col2:
    NumCreditLines = st.slider("Number of Credit Lines",  min_value=0,    max_value=4)
    InterestRate   = st.number_input("Interest Rate (%)", min_value=1.0,  max_value=30.0)
    LoanTerm       = st.number_input("Loan Term (months)",min_value=6,    max_value=360,      value=60,)
    DTIRatio       = st.slider("Debt to Income Ratio",               min_value=0.1,  max_value=1.0,      value=0.3,)

st.divider()


if st.button("🔍 Predict Loan Default", use_container_width=True):

    # Call predict() from main.py — returns a dict
    result = predict(
        Age            = Age,
        Income         = Income,
        LoanAmount     = LoanAmount,
        CreditScore    = CreditScore,
        MonthsEmployed = MonthsEmployed,
        NumCreditLines = NumCreditLines,
        InterestRate   = InterestRate,
        LoanTerm       = LoanTerm,
        DTIRatio       = DTIRatio
    )


    st.subheader("📊 Prediction Result")

    if result["is_default"]:
        st.error(f"⚠️  **Customer WILL Default**  |  Default Probability: `{result['default_prob']:.2%}`")
    else:
        st.success(f"✅  **Customer will NOT Default**  |  Default Probability: `{result['default_prob']:.2%}`")

    # Probability
    st.markdown("#### Default Probability")
    st.progress(float(result["default_prob"]))


    with st.expander("🔧 View Calculated Feature Engineering Values"):
        st.markdown("These are **auto-calculated** from your inputs — you don't need to enter them manually.")
        eng = result["engineered"]

        feat_col1, feat_col2 = st.columns(2)
        with feat_col1:
            st.metric("Loan To Income",           f"{eng['LoanToIncome']:.4f}")
            st.metric("Monthly Payment Estimate",  f"{eng['MonthlyPaymentEstimate']:.2f}")
            st.metric("Payment To Income Ratio",   f"{eng['PaymentToIncomeRatio']:.4f}")
            st.metric("Risk Score",                f"{eng['RiskScore']:.4f}")
        with feat_col2:
            st.metric("Financial Stress",          f"{eng['FinancialStress']:.4f}")
            st.metric("Employment Stability",      f"{eng['EmploymentStability']:.4f}")
            st.metric("Credit Pressure",           f"{eng['CreditPressure']:.4f}")


    st.markdown("#### Probability Breakdown")
    prob_col1, prob_col2 = st.columns(2)
    prob_col1.metric("✅ No Default", f"{result['no_def_prob']:.2%}")
    prob_col2.metric("⚠️ Default",    f"{result['default_prob']:.2%}")