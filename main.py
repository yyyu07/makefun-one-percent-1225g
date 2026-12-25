"""One Percent, One Last Line.

Prints one line (under 160 characters): the dramatic, funny last
words of a phone clinging to 1 percent battery.
"""

LINE = "One percent left, so listen: close the 47 tabs you swore you'd read, and tell my charger I held on as long as I could."


def main() -> None:
    assert len(LINE) < 160, f"line is {len(LINE)} characters, not under the 160 limit"
    print(LINE)


if __name__ == "__main__":
    main()
