import pandas as pd

df1 = pd.DataFrame({
    "Name": ["Amit", "Riya"],
    "Marks": [80, 90]
})

df2 = pd.DataFrame({
    "Name": ["John", "Priya"],
    "Marks": [75, 85]
})

result = pd.concat([df1, df2])
print(result)