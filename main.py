import os

TIP = (
    "Tip: Press E to talk to landlord Marco about the 3rd rent hike; "
    "equip the broken kettle, your only party member who still boils."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TIP)


if __name__ == "__main__":
    main()
