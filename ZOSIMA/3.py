import sys
import pandas as pd


def main() -> None:
    tokens = sys.stdin.read().split()
    if not tokens:
        return

    n = int(tokens[0])
    rows = []
    idx = 1

    for _ in range(n):
        if idx + 1 >= len(tokens):
            break
        category = tokens[idx]
        raw_val = tokens[idx + 1]
        idx += 2
        rows.append({"category": category, "value": raw_val})

    df = pd.DataFrame(rows, columns=["category", "value"])
    if df.empty:
        print("Missing Values Filled: 0")
        df.to_csv("cleaned_data.csv", index=False)
        return

    # Convert 'value' to numeric ('NA' becomes NaN)
    df["value"] = pd.to_numeric(df["value"], errors="coerce")

    missing_count = int(df["value"].isna().sum())

    # Replace missing values with each category's mean of available values
    category_means = df.groupby("category")["value"].transform("mean")
    df["value"] = df["value"].fillna(category_means)

    print(f"Missing Values Filled: {missing_count}")

    # Display final average per category in alphabetical order (2 decimal places)
    summary = (
        df.groupby("category", as_index=False)["value"]
        .mean()
        .sort_values(by="category", ascending=True)
    )
    for _, row in summary.iterrows():
        print(f"{row['category']}: {row['value']:.2f}")

    # Save cleaned records to CSV
    df.to_csv("cleaned_data.csv", index=False)


if __name__ == "__main__":
    main()