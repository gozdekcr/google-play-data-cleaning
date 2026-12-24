import pandas as pd

df = pd.read_csv("data/googleplaystore.csv")

# How many rows and columns? What do the first rows look like?
print(df.shape)
print(df.head())

# How many values are filled in each column? Number or text?
df.info()

# Which app has no Type?
print(df[df["Type"].isna()][["App", "Type", "Price", "Installs"]])

# Reviews should be a number. Which row cannot be converted?
print(df[pd.to_numeric(df["Reviews"], errors="coerce").isna()].T)

# Which apps are in the table more than once?
print(df["App"].value_counts().head())
