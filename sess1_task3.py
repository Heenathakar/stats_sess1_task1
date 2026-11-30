'''<p>Create a machine-learning-ready feature matrix `X` of shape (400, 5)
as a float NumPy array, using year, tickets_bought, 
amount_paid_inr, ticket_type coded as Free = 0, Standard = 1, VIP = 2, and branch coded as numbers.
Create a target vector `y` that is 1 when feedback_score is 4 or more, else 0. Save both with `np.savez`
as 'fest_ml_ready.npz'. Constraint: Do not use scikit-learn.</p>'''



import pandas as pd
import numpy as np

# Read dataset
df = pd.read_csv("fest_registrations.csv")

# Encode ticket_type
ticket_mapping = {
    "Free": 0,
    "Standard": 1,
    "VIP": 2
}

df["ticket_type"] = df["ticket_type"].map(ticket_mapping)

# Encode branch into numbers
df["branch"] = pd.factorize(df["branch"])[0]

# Create feature matrix X
X = df[
    ["year", "tickets_bought", "amount_paid_inr",
     "ticket_type", "branch"]
].to_numpy(dtype=float)

# Create target vector y
y = (df["feedback_score"] >= 4).astype(int).to_numpy()

# Check shapes
print("X Shape:", X.shape)
print("y Shape:", y.shape)

print("\nFeature Matrix X:")
print(X)

print("\nTarget Vector y:")
print(y)

# Save both arrays
np.savez("fest_ml_ready.npz", X=X, y=y)

print("\nFile saved successfully!")
