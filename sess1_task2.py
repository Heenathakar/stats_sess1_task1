'''<p>Build a business summary table named 'event_summary' using 
`groupby('event_type')`, with the number of registrations,
total revenue in rupees, average tickets bought and average feedback_score for each event, sorted by revenue. 
Save it as 'event_summary.csv' and add a column promote_first that
is True only for the event with the highest total revenue.</p>'''

import pandas as pd 
import numpy as np 

df = pd.DataFrame({
    "registration_id": [1, 2, 3, 4, 5, 6],
    "age": [21, 25, 19, 30, 22, 28],
    "ticket_price": [500.50, 700.00, 300.50, 800.00, 450.00, 600.00],
    "event_type": ["Music", "Dance", "Food", "Music", "Dance", "Food"],
    "payment_mode": ["UPI", "Cash", "Card", "UPI", "Card", "Cash"],
    "feedback_score": [5, 4, 3, 5, 4, 5],
    "tickets_bought": [2, 3, 1, 4, 2, 3],
    "revenue": [1000, 2100, 300, 3200, 900, 1800]
})

df.to_csv("fest_registrations.csv", index=False)

print("Original Dataset:")
event_summary = df.groupby("event_type").agg(
    registrations=("event_type", "count"),
    total_revenue=("revenue", "sum"),
    avg_tickets=("tickets_bought", "mean"),
    avg_feedback=("feedback_score", "mean")
).reset_index()

# Sort by revenue
event_summary = event_summary.sort_values(
    by="total_revenue",
    ascending=False
)

# Add promote_first column
event_summary["promote_first"] = False

event_summary.loc[
    event_summary.index[0], "promote_first"
] = True

# Save event summary
event_summary.to_csv("event_summary.csv", index=False)

print("\nEvent Summary:")
print(event_summary)

print("\nAll CSV files saved successfully!")
