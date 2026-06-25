import pandas as pd

# Load the data
import os

data = pd.read_csv(os.path.join("data", "pune_traffic_data.csv"))
# Print all column names to find the correct one
print("Available Columns:")
print(data.columns)

# Display a few rows to understand the structure
print("\nSample Data:")
print(data.head())
