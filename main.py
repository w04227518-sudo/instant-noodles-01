import os

LINE = (
    "★★☆☆☆ Third night this week he boiled me at 2:17 a.m. for a deadline "
    "he invented, ate me over a crumb-filled keyboard, and whispered "
    "'tomorrow I'll change' — I expire in 2027 and don't believe him."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
