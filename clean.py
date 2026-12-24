import pandas as pd

# Read everything as text first, then convert each column ourselves
raw = pd.read_csv("data/googleplaystore.csv", dtype=str)
df = raw.copy()

# Type is empty for one app. Its price is 0, so it must be free.
df.loc[df["Type"].isna(), "Type"] = "Free"

# Row 10472 has no category, so every value moved one column to the left.
# Move them back and leave the category empty, because we do not know it.
df.loc[10472, "Rating":] = df.loc[10472, "Category":"Current Ver"].to_numpy()
df.loc[10472, "Category"] = None

# Now every value is a real number, so we can convert these columns
df["Reviews"] = pd.to_numeric(df["Reviews"])
df["Rating"] = pd.to_numeric(df["Rating"])

# "10,000+" -> 10000 (it means "at least 10,000")
df["Installs"] = pd.to_numeric(df["Installs"].str.replace("[,+]", "", regex=True))

# "$4.99" -> 4.99
df["Price"] = pd.to_numeric(df["Price"].str.replace("$", "", regex=False))

# "19M" -> 19 and "201k" -> 0.2, so every size is in MB.
# "Varies with device" cannot become a number, so it stays empty.
df["Size_MB"] = pd.to_numeric(df["Size"].str[:-1], errors="coerce")
df.loc[df["Size"].str.endswith("k"), "Size_MB"] /= 1024
df = df.drop(columns="Size")

# Some apps are in the table many times (ROBLOX has 9 rows).
# Reviews only add up over time, so the row with the most reviews is the newest one.
df = df.sort_values("Reviews", ascending=False).drop_duplicates("App").sort_index()

# Rating stays empty when we do not know it. Most of these apps have almost no reviews.

# "January 7, 2018" -> a real date
df["Last Updated"] = pd.to_datetime(df["Last Updated"], format="%B %d, %Y")

# Apps like "I am rich" cost $380-400. They are real apps with real prices, so they stay.
# They pull the average price up, so the median is the better summary for price.

df.to_csv("data/googleplaystore_clean.csv", index=False)

# Before and after
paid = df.loc[df["Price"] > 0, "Price"]
summary = pd.DataFrame(
    {
        "Before": [len(raw), raw["App"].duplicated().sum(), raw["Type"].isna().sum(), pd.to_numeric(raw["Rating"]).max()],
        "After": [len(df), df["App"].duplicated().sum(), df["Type"].isna().sum(), df["Rating"].max()],
    },
    index=["Rows", "Repeated app names", "Empty Type", "Highest rating"],
)
print(summary.astype(int))
print("\nColumn types after cleaning:")
print(df.dtypes)
print(f"\nPaid apps: average price ${paid.mean():.2f}, median price ${paid.median():.2f}")
