import pandas as pd

df = pd.read_csv("quotes.csv")

print(df.head())
print(df.info())
print(df.describe())
print(df.isnull().sum())
df = df.drop_duplicates()
df["length"] = df["Quotes"].apply(len)

print(df.head())
print("Total Quotes:", len(df))
print("Max Length:", df["length"].max())
print("Min Length:", df["length"].min())
print("Average Length:", df["length"].mean())
import matplotlib.pyplot as plt

plt.hist(df["length"])
plt.title("Quote Length Distribution")
plt.xlabel("Length")
plt.ylabel("Frequency")
plt.show()
df.to_csv("quotes_cleaned.csv", index=False)