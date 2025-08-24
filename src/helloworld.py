import  pandas as pd

print(pd.__version__)

df=pd.read_csv('test.csv',sep=",")

print(df.head())
## Display the first few rows of the DataFrame.
print(df.info)
## Summary statistics for numerical columns.
print(df.describe())

## select column
print('------------------')
print(df['Department'])
## Select multiple columns
print('----------111--------')
print(df[['ID', 'Age','Salary']])

## Filter row
print(df[df['Salary'] > 50000])

# Average salary by department
## Average Salary by Dept
print(df.groupby('Department')['Salary'].mean())