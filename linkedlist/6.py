import pandas as pd

df = pd.DataFrame({
    'Name': ['Asha', 'Ravi', 'Neha'],
    'Marks': [78, 65, 92]
})

print(df)
print(df.head())
#if we dont pass any number to head() function, it will display first 5 rows of the dataframe. If we pass n=2, it will display first 2 rows of the dataframe.

print(df['Marks'].mean())