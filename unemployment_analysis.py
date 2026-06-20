# Import Libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
data = pd.read_csv("Unemployment_in_India.csv")

# Display First 5 Rows
print("First 5 Rows:\n")
print(data.head())

# Dataset Information
print("\nDataset Info:\n")
print(data.info())

# Check Missing Values
print("\nMissing Values:\n")
print(data.isnull().sum())

# Rename Columns (optional for easy use)
data.columns = ['States', 'Date', 'Frequency',
                'Estimated Unemployment Rate',
                'Estimated Employed',
                'Estimated Labour Participation Rate',
                'Region']

# Remove Missing Values
data = data.dropna()

# Convert Date Column
data['Date'] = pd.to_datetime(data['Date'])

# Plot 1 - Unemployment Rate by Date
plt.figure(figsize=(12,6))

sns.lineplot(
    x='Date',
    y='Estimated Unemployment Rate',
    data=data
)

plt.title("Unemployment Rate Over Time")
plt.xticks(rotation=45)

plt.show()

# Plot 2 - Unemployment Rate by Region
plt.figure(figsize=(10,6))

sns.barplot(
    x='Region',
    y='Estimated Unemployment Rate',
    data=data
)

plt.xticks(rotation=45)

plt.title("Average Unemployment Rate by Region")

plt.show()

# Average Unemployment Rate
avg_rate = data['Estimated Unemployment Rate'].mean()

print("\nAverage Unemployment Rate:", avg_rate)

plt.figure(figsize=(8,5))

sns.heatmap(data.corr(numeric_only=True),
            annot=True,
            cmap='coolwarm')

plt.title("Correlation Heatmap")

plt.show()

plt.figure(figsize=(12,6))

sns.barplot(
    x='States',
    y='Estimated Unemployment Rate',
    data=data
)

plt.xticks(rotation=90)

plt.title("State-wise Unemployment Rate")

plt.show()

plt.figure(figsize=(12,6))

sns.barplot(
    x='States',
    y='Estimated Unemployment Rate',
    data=data
)

plt.xticks(rotation=90)

plt.title("State-wise Unemployment Rate")

plt.show()

covid_data = data[data['Date'] >= '2020-03-01']

plt.figure(figsize=(12,6))

sns.lineplot(
    x='Date',
    y='Estimated Unemployment Rate',
    data=covid_data
)

plt.title("Covid-19 Impact on Unemployment")

plt.xticks(rotation=45)

plt.show()

region_data = data.groupby('Region')[
    'Estimated Unemployment Rate'
].mean()

plt.figure(figsize=(8,8))

plt.pie(
    region_data,
    labels=region_data.index,
    autopct='%1.1f%%'
)

plt.title("Region-wise Unemployment Distribution")

plt.show()

