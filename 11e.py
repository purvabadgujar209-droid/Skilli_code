import pandas as pd

data = {
    "Name": ["Amit", "Riya", "John", "Priya"],
    "Marks": [80, 95, 65, 85],
    "Age": [21, 22, 20, 23]
}

df = pd.DataFrame(data)
print(df)