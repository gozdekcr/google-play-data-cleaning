# Google Play Data Cleaning

I cleaned a messy dataset of Google Play apps with pandas. I wanted to learn how to read a dataset, find what is wrong with it and decide what to do about each problem.

**Question behind it:** what do popular apps have in common?

**Data:** [Google Play Store Apps](https://www.kaggle.com/datasets/lava18/google-play-store-apps) by Lavanya Gupta on Kaggle, collected in 2018. One row is one app. The data is shared under the [Creative Commons Attribution 3.0 license](https://creativecommons.org/licenses/by/3.0/). I changed it: `data/googleplaystore_clean.csv` is my cleaned version.

## Run it

```bash
pip install -r requirements.txt
python explore.py
python clean.py
```

`explore.py` looks for problems. `clean.py` fixes them and saves `data/googleplaystore_clean.csv`. The original file never changes.

## Before and after

| | Before | After |
|---|---|---|
| Rows | 10,841 | 9,660 |
| Repeated rows for the same app name | 1,181 | 0 |
| Number columns | 1 (`Rating`) | 5 (`Rating`, `Reviews`, `Installs`, `Price`, `Size_MB`) |
| Highest rating (out of 5) | 19 | 5 |
| Empty `Type` | 1 | 0 |
| `Last Updated` | Text | Date |
| Average installs per row | 15.5 million | 7.8 million |

## My decisions

| Problem | Decision | Why |
|---|---|---|
| One app had no `Type` | Wrote `Free` | Its price is 0, so it must be free |
| Row 10472 had no category, so all its values moved one column to the left | Moved them back, left the category empty | The information was not lost, it was only in the wrong place |
| `Installs` and `Price` were text, like `10,000+` and `$4.99` | Removed the signs and made them numbers | You cannot calculate with text |
| Sizes were in both MB and KB | Converted all to MB | They must be in the same unit to compare |
| Size was `Varies with device` in 1,695 rows | Left it empty | 0 MB would be a lie. Deleting them would remove many of the most popular apps |
| The same app appeared many times (ROBLOX had 9 rows) | Kept the row with the most reviews | Reviews add up over time, so it is the newest row and nothing is lost |
| 1,463 apps have no rating | Left it empty | We do not know it. An average would give a good score to apps nobody rated |
| "I am rich" apps cost $380–400 | Kept them | They are real apps with real prices, so there is no reason to delete them |

The "I am rich" apps are outliers. They raise the average price of paid apps to $14.06, but the median is only $2.99. For price, the median describes a normal paid app better.

## What I learned

- One broken row can turn a whole column into text. A single `3.0M` in `Reviews` did that.
- If I do not know a value, I leave it empty. I do not make up a number.
- Repeated rows can change the result a lot. Average installs were almost twice as high before I removed them.

## Limits

- Different apps can have the same name. I found 14 names, like `Calculator`, where the review counts are very different, so a few real apps may be lost.
- The data is from 2018 and does not show how an app grew over time.
- `10,000+` means "at least 10,000", so the install numbers are not exact.

## Next step

Compare it with App Store data, and use this clean file in a small machine learning project.

Claude helped me with the code and the English text. I chose the topic and made the decisions in the table.
