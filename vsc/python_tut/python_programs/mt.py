# Air Quality Impact on Health - Predictive Analysis Project

# Step 1: Import Required Libraries
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.preprocessing import LabelEncoder

# Step 2: Create Synthetic Dataset
data = {
    'Age': [45, 22, 65, 34, 29, 72, 51, 39, 60, 25],
    'Gender': ['Male', 'Female', 'Female', 'Male', 'Female', 'Male', 'Female', 'Male', 'Male', 'Female'],
    'Smoker': ['Yes', 'No', 'No', 'Yes', 'No', 'Yes', 'No', 'Yes', 'Yes', 'No'],
    'Location': ['Delhi', 'Kathmandu', 'Delhi', 'Mumbai', 'Delhi', 'Mumbai', 'Kathmandu', 'Delhi', 'Mumbai', 'Kathmandu'],
    'AQI': [290, 70, 310, 160, 200, 240, 90, 320, 180, 80],
    'PM2.5': [150, 35, 180, 90, 110, 130, 40, 200, 100, 30],
    'PM10': [200, 40, 220, 120, 140, 160, 50, 240, 130, 45],
    'NO2': [60, 20, 75, 45, 50, 55, 25, 80, 48, 22],
    'Temp': [30, 26, 31, 29, 28, 30, 27, 32, 29, 26],
    'PreExistingCondition': ['Yes', 'No', 'Yes', 'No', 'No', 'Yes', 'Yes', 'No', 'Yes', 'No'],
    'HospitalVisit': [1, 0, 1, 0, 0, 1, 1, 0, 1, 0]
}

df = pd.DataFrame(data)

# Step 3: Encode Categorical Variables
le = LabelEncoder()
for col in ['Gender', 'Smoker', 'Location', 'PreExistingCondition']:
    df[col] = le.fit_transform(df[col])

# Step 4: Define Features and Target
X = df.drop('HospitalVisit', axis=1)
y = df['HospitalVisit']

# Step 5: Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 6: Train Model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Step 7: Evaluate Model
y_pred = model.predict(X_test)
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))
