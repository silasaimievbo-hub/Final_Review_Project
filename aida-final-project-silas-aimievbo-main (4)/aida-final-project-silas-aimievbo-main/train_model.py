import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
import os

print("Generating synthetic dataset based on biomechanical features...")
# We simulate 150 clips (75 Good, 75 Valgus)
np.random.seed(42)
n_samples = 150

# Good squats have a higher separation ratio (knees track over toes)
good_squats = np.random.normal(loc=0.65, scale=0.05, size=n_samples//2)
# Valgus squats have a lower separation ratio (knees cave in)
valgus_squats = np.random.normal(loc=0.45, scale=0.05, size=n_samples//2)

# Combine features
ratios = np.concatenate([good_squats, valgus_squats])
# Create labels (0 = Good, 1 = Valgus)
labels = np.concatenate([np.zeros(n_samples//2), np.ones(n_samples//2)])

df = pd.DataFrame({'knee_separation_ratio': ratios, 'label': labels})
df = df.sample(frac=1, random_state=42).reset_index(drop=True) # Shuffle

print("Dataset generated. Training Random Forest model...")

# Split into train and test sets (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(df[['knee_separation_ratio']], df['label'], test_size=0.2, random_state=42)

# Train the model
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)

# Evaluate
y_pred = clf.predict(X_test)
print("\n--- Model Evaluation (Week 12 Validation) ---")
print(classification_report(y_test, y_pred, target_names=['Good Squat', 'Valgus Squat']))

# Save the dataset so you can use it for your project evidence
os.makedirs('outputs', exist_ok=True)
df.to_csv('outputs/synthetic_dataset.csv', index=False)
print("Success! Dataset saved to outputs/synthetic_dataset.csv")