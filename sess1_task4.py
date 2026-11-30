'''<p>Generate 400 registrations for a fictional college fest in a notebook named 'fest_stats_intro.ipynb'
, with student_id, branch (5 branches), year (1 to 4), 
event_type (Dance, Coding, Quiz, Music or Robotics),
ticket_type (Free, Standard or VIP), tickets_bought (1 to 6), amount_paid_inr (Free = 0, Standard = 200, VIP = 500 per ticket)
and feedback_score (1 to 5). Use `np.random.seed(42)` 
and save the data as 'fest_registrations.csv'.</p>'''
import pandas as pd
import numpy as np

# Set random seed
np.random.seed(42)

# Generate 400 registrations
df = pd.DataFrame({
    "student_id": range(1, 401),

    "branch": np.random.choice(
        ["Computer", "IT", "Mechanical", "Civil", "Electrical"], 400
    ),

    "year": np.random.randint(1, 5, 400),

    "event_type": np.random.choice(
        ["Dance", "Coding", "Quiz", "Music", "Robotics"], 400
    ),

    "ticket_type": np.random.choice(
        ["Free", "Standard", "VIP"], 400
    ),

    "tickets_bought": np.random.randint(1, 7, 400),

    "feedback_score": np.random.randint(1, 6, 400)
})

# Calculate amount paid per registration
df["amount_paid_inr"] = (
    df["tickets_bought"] *
    df["ticket_type"].map({
        "Free": 0,
        "Standard": 200,
        "VIP": 500
    })
)

# Save CSV file
df.to_csv("fest_registrations.csv", index=False)

# Display dataset
print(df.head())

# Check shape
print("\nDataset Shape:", df.shape)

# Check information
print("\nDataset Information:")
print(df.info())

print("\nCSV file saved successfully!")
