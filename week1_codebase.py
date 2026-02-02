import pandas as pd
import matplotlib.pyplot as plt

# Dataset: Iris (public CSV link)
url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv"
df = pd.read_csv(url)

print("✅ Dataset loaded!")
print("Shape (rows, columns):", df.shape)

print("\n🔹 First 5 rows:")
print(df.head())

print("\n🔹 Summary statistics:")
print(df.describe())

print("\n🔹 Missing values per column:")
print(df.isna().sum())

# Simple plot
df["sepal_length"].hist()
plt.title("Sepal Length Distribution")
plt.xlabel("sepal_length")
plt.ylabel("count")
plt.show()
