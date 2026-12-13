import pandas as pd

data = {
    "Name": ["Purva", "Om", "Raj", "Ram", "Sneha"],
    "Age": [22, 23, 21, 24, 22],
    "Department": ["IT", "CS", "IT", "CS", "IT"],
    "Python": [85, 67, 90, 56, 78],
    "DSA": [78, 88, 65, 90, 82]
}

df = pd.DataFrame(data)

print(df)