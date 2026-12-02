import pandas as pd

try:
    df = pd.read_csv("missing_file.csv")
except FileNotFoundError:
    print("File does not exist.")
