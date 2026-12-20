import os


def main():
    line = "Go ahead, snooze my watering reminder a third time — the plastic fern you bought to replace me won't tell."
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
