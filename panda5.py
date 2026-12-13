df = pd.DataFrame({
    "Name": ["A", "B", "C"],
    "Age": [20, 21, 22],
    "Marks": [80.5, 90.5, 75.5]
})

print(df.select_dtypes(include="number"))