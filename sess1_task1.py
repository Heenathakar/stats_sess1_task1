'''<p>Build a DataFrame named 'variable_types' with one row per column of
'fest_registrations.csv' and the columns column, data_type (Numerical-Discrete, Numerical-Continuous, Categorical-Nominal or Categorical-Ordinal) and three example values. Define the data_type values yourself in a dictionary. Constraint: Use `select_dtypes` 
to check that every column you marked numerical really is numeric.</p>'''

'''registration_id": "Numerical-Discrete",
    "age": "Numerical-Discrete",
    "ticket_price": "Numerical-Continuous",
    "event_type": "Categorical-Nominal",
    "payment_mode": "Categorical-Nominal",
    "feedback_score": "Numerical-Discrete"



Create a DataFrame named variable_types containing:
1. column: Name of each column in the dataset.
2. data_type: Type of variable, such as:
   - Numerical-Discrete
   - Numerical-Continuous
   - Categorical-Nominal
   - Categorical-Ordinal
3. example values: Three sample values from each column.
Dictionary: Used to manually define the data type of each column.

select_dtypes(): Used to check whether all columns marked as numerical actually contain numeric data.

Final Output: A table named variable_types with one row for each dataset column'''