import pandas as pd

data = {
    "Name": ["Purva", "Om", "Raj", "Ram"],
    "Python": [67, 87, 56, 88],
    "DSA": [98, 23, 56, 78],
    "ADBMS": [45, 56, 78, 98]
}

df = pd.DataFrame(data)

print(df)