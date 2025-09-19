import pandas as pd
data=pd.read_csv(r'C:\Users\saiju\Downloads\electricity.csv.zip')
# print(data)
print(pd.options.display.max_rows)
print(pd.options.display.max_columns)
print(pd.options.display.max_categories)
print(data.head(5))
print(data.tail(5))