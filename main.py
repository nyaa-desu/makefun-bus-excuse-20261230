import os

SENTENCE = (
    "Look, I saw you waving like you were landing a plane, but I was six "
    "minutes late, my next-stop bell had been stuck ringing since the depot, "
    "and braking would have sent forty standing passengers surfing into the "
    "fare box, so I saved the timetable and sacrificed your dignity."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
