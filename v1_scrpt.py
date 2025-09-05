# venv1_script.py
import pandas as pd
import pickle

df = pd.DataFrame({
    'name': ['Alice', 'Bob'],
    'age': [25, 30]
})

with open('people.pkl', 'wb') as f:
    pickle.dump(df, f)
