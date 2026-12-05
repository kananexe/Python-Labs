import sys
import pandas as pd


def main() -> None:
    tokens = sys.stdin.read().split()
    if not tokens:
        return

    n = int(tokens[0])
    records = []
    idx = 1

    for _ in range(n):
        if idx + 2 >= len(tokens):
            break
        name = tokens[idx]
        marks = float(tokens[idx + 1])
        attendance = float(tokens[idx + 2])
        idx += 3
        records.append({
            "name": name,
            "marks": marks,
            "attendance": attendance,
        })

    df = pd.DataFrame(records, columns=["name", "marks", "attendance"])
    if df.empty:
        print("No Eligible Students")
        print("Total Eligible: 0")
        return

    eligible = df[(df["marks"] >= 60) & (df["attendance"] >= 75)].copy()

    if eligible.empty:
        print("No Eligible Students")
        print("Total Eligible: 0")
        return

    eligible = eligible.sort_values(
        by=["marks", "name"],
        ascending=[False, True],
        kind="mergesort",
    ).reset_index(drop=True)

    for _, row in eligible.iterrows():
        marks_str = f"{row['marks']:g}"
        att_str = f"{row['attendance']:g}"
        print(f"{row['name']} {marks_str} {att_str}")

    print(f"Total Eligible: {len(eligible)}")


if __name__ == "__main__":
    main()