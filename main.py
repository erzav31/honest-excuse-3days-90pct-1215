import os

ENTRY = "Sorry, boss: I spent 3 days polishing the 10% you can see and 20 minutes panicking about the 90% you can't, so the deadline didn't slip \u2014 it was never standing up."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
