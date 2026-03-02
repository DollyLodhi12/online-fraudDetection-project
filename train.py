
import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
import joblib

# 1) Generate synthetic data resembling transaction features
# Features: amount, oldbalanceOrg, newbalanceOrig, type_code (0..3)
X, y = make_classification(
    n_samples=10000,
    n_features=4,
    n_informative=3,
    n_redundant=0,
    n_clusters_per_class=1,
    weights=[0.98, 0.02], # mimic fraud rarity (~2% fraud)
    flip_y=0.01,
    random_state=42
)

# Postprocess: make features positive and scale amounts to realistic ranges
rng = np.random.RandomState(42)
amount = np.abs(X[:,0]) * 2000  # amounts in range approx 0-2000
oldbalanceOrg = np.abs(X[:,1]) * 3000
newbalanceOrig = np.abs(X[:,2]) * 3000
type_code = (np.abs(X[:,3]) * 4).astype(int) % 4  # 4 transaction types

df = pd.DataFrame({
    'amount': amount,
    'oldbalanceOrg': oldbalanceOrg,
    'newbalanceOrig': newbalanceOrig,
    'type_code': type_code,
    'isFraud': y
})

# Save a sample CSV for quick testing
df.sample(20, random_state=1).to_csv('sample_transactions.csv', index=False)

# Train/test split
X = df[['amount','oldbalanceOrg','newbalanceOrig','type_code']]
y = df['isFraud']

X_train, X_test, y_train, y_test = train_test_split(X, y, stratify=y, test_size=0.2, random_state=42)

# Build pipeline: scaler + model
pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('clf', RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1))
])

pipeline.fit(X_train, y_train)

# Save pipeline (contains scaler + model)
joblib.dump(pipeline, 'model.pkl')
print('Saved model to model.pkl')

# Evaluate quickly
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
y_pred = pipeline.predict(X_test)
y_proba = pipeline.predict_proba(X_test)[:,1]

print('Classification report:\n', classification_report(y_test, y_pred, digits=4))
print('ROC AUC:', roc_auc_score(y_test, y_proba))
