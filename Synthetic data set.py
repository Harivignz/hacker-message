import pandas as pd

# Load the dataset
df = pd.read_csv('chennai_food_orders_flexible.csv')

# Check for missing data in each column
print(df.isnull().sum())  # This will show the number of missing values in each column

# If there are no missing values, it should print zeros for each column
print(df.dtypes)  # Check the data types of each column
print(df.describe())  # Statistical summary of numerical columns
print(df.groupby('Area Name')['Order Value Category'].value_counts())
import seaborn as sns
import matplotlib.pyplot as plt

# Distribution of order values
sns.countplot(data=df, x='Order Value Category')
plt.show()
