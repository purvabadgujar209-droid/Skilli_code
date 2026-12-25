import pandas as pd

data = {
    "Name": ["Amit", "Riya", "Amit", "John", "Riya"],
    "City": ["Pune", "Mumbai", "Pune", "Delhi", "Mumbai"],
    "Marks": [80, 90, 80, 75, 90]
}

df = pd.DataFrame(data)

print(df)