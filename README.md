# Bank Loan Default Predictor

### 🏦 Smart Risk Assessment with Machine Learning
The Bank Loan Default Predictor is a professional-grade web application designed to help financial institutions assess the risk of loan applicants. By leveraging a high-performance XGBoost model and advanced feature engineering, this tool provides real-time default probability assessments to safeguard lending portfolios and improve decision-making accuracy.

---

## 🚀 Key Features

*   **Interactive Risk Assessment:** A user-friendly Streamlit interface for entering complex customer profiles including income, credit score, and debt ratios.
*   **Advanced Feature Engineering:** Automatically computes 7 critical financial indicators (e.g., Debt-to-Income, Risk Score, Employment Stability) to refine prediction accuracy.
*   **Probability-Based Predictions:** Provides granular default probabilities rather than just binary classifications, allowing for nuanced risk management.
*   **Metric Visualization:** Displays auto-calculated financial stress metrics and probability breakdowns using intuitive UI components.
*   **Threshold-Optimized Logic:** Uses a tuned classification threshold to balance precision and recall for financial safety.

---

## 🛠️ Tech Stack

| Category | Technology |
| :--- | :--- |
| **Language** | Python 3.x |
| **Framework** | Streamlit |
| **ML Libraries** | XGBoost, Scikit-learn |
| **Data Analysis** | Pandas, NumPy |
| **Model Persistence** | Pickle |

---

## 📁 Project Structure

```text
Bank_loan_default/
├── frontend.py           # Main UI entry point (Streamlit application)
├── main.py               # Core logic, feature engineering, and model inference
├── model_d.pkl          # Pre-trained XGBoost classification model
├── threshold.pkl        # Optimized probability threshold for classification
├── requirements.txt      # Project dependencies and versions
└── Loan_default.zip      # Source dataset/archive (for reference)
```

---

## ⚙️ Getting Started

### Prerequisites
*   Python 3.8 or higher
*   `pip` (Python package installer)

### Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/YourUsername/Bank_loan_default.git
    cd Bank_loan_default
    ```

2.  **Create a virtual environment (Optional but Recommended):**
    ```bash
    python -m venv venv
    # For Windows:
    .\venv\Scripts\activate
    # For Linux/Mac:
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

---

## 📖 Usage

1.  **Run the Streamlit application:**
    ```bash
    streamlit run frontend.py
    ```

2.  **Using the App:**
    *   Navigate to the local URL provided in the terminal (usually `http://localhost:8501`).
    *   Fill in the **Customer Information** (Age, Income, Credit Score, etc.).
    *   Click the **🔍 Predict Loan Default** button.
    *   Review the **Prediction Result**, probability progress bars, and expanded **Engineered Features**.

---

## 🤝 Contributing

Contributions are welcome! If you'd like to improve the model or add new features, please follow these steps:
1.  Fork the project.
2.  Create your Feature Branch (`git checkout -b feature/AmazingFeature`).
3.  Commit your changes (`git commit -m 'Add some AmazingFeature'`).
4.  Push to the branch (`git push origin feature/AmazingFeature`).
5.  Open a Pull Request.

---

## 📄 License

This project is licensed under the [MIT License](LICENSE) (placeholder). Please refer to the LICENSE file in the repository for full details.
