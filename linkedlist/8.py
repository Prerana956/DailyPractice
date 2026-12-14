import pandas as pd

df = pd.DataFrame({
    'Name': ['Asha', 'Ravi', 'Neha'],
    'Marks': [78, 65, 92]
})

print(df)
print(df.head(2))
print(df['Marks'].mean())