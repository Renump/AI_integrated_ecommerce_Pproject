import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# 🧠 Step 1: Sample dataset
data = {
    'Age': [20, 25, 30, 35, 40, 45, 50],
    'Gender': [0, 1, 0, 1, 0, 1, 0],  # 0=female, 1=male
    'Category': [1, 2, 3, 1, 2, 3, 1],  # 1=Beauty,2=Food,3=Health
    'Recommended': [2, 3, 1, 2, 3, 1, 2]  # product IDs
}
df = pd.DataFrame(data)

X = df[['Age', 'Gender', 'Category']]
y = df['Recommended']

# 🧠 Step 2: Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

# 🧠 Step 3: Save model
import os
import joblib

# your RandomForest training code above this remains same

# ✅ Force save path to the same directory as this script
model_path = os.path.join(os.path.dirname(__file__), 'rf_recommendation.pkl')
joblib.dump(model, model_path)
print(f"✅ Model trained and saved successfully at: {model_path}")
