import pandas as pd

data = {
    "Name": ["Amit", "Riya", "John", "Priya"],
    "Age": [21, 22, 20, 23],
    "Marks": [80, 90, 75, 85]
}

df = pd.DataFrame(data)
print(df)