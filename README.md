
# Online Payment Fraud Detection - Ready-to-run Project

This is a self-contained AI/ML project that trains a simple fraud detection model on synthetic data and exposes a web interface (Streamlit) for testing predictions.

## Contents
- `train.py` - generates synthetic transaction data, trains a RandomForest model, and saves `model.pkl` and `scaler.pkl`.
- `app.py` - Streamlit app that loads the saved model and offers a form to input transaction details and get a prediction.
- `sample_transactions.csv` - a few example transactions you can try with the app.
- `requirements.txt` - Python packages required.
- `README.md` - this file.

## How to run (on your machine)
1. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate   # mac/linux
   venv\Scripts\activate    # windows
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Train the model (this will create `model.pkl` and `scaler.pkl` and `data_sample.csv`):
   ```bash
   python train.py
   ```
4. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```
   Open the displayed `http://localhost:8501` in your browser.

## Notes
- The dataset is synthetic (generated) so the model is for demonstration and learning purposes only. Replace with a real dataset (like Kaggle's `creditcard.csv`) for production-grade work.
- The project uses a simple pipeline: StandardScaler + RandomForestClassifier.
- If you want a Flask app instead, I can provide one — tell me which you'd prefer.

Enjoy! 🚀
