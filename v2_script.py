# venv2_script.py
import pickle

with open('people.pkl', 'rb') as f:
    df = pickle.load(f)

print(df)
