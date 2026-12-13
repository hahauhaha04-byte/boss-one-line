import os

LINE = (
    "Boss, I legally married your 2am 'urgent' ping, so now every "
    "Friday 6pm 'quick question' owes me child support and my weekends back."
)


def main() -> None:
    # One line only: HR has left the chat.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
