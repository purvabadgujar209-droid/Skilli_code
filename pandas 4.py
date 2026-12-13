import pandas as pd

df = pd.DataFrame({
    "Name": ["Purva", "Om", "Raj"],
    "Marks": [85, 90, 76]
})

df.insert(1, "Roll_No", [101, 102, 103])

print(df)