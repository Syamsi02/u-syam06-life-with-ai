import os

LINE = "My AI assistant reminded me to drink water, then asked if I wanted a 40-slide deck about hydration."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
