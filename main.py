#!/usr/bin/env python3
"""make.fun bounty entry: The Painfully Honest Out-of-Office.

An out-of-office reply with zero corporate polish and total honesty.
"""

LINE = (
    "Out of office until Monday: I am not checking email, I am not "
    "thinking about the quarterly report, and yes, I saw your urgent "
    "message — I am choosing peace. It can wait. So can I, apparently."
)


def out_of_office():
    """Return the painfully honest out-of-office reply."""
    return LINE


def main():
    print(out_of_office())


if __name__ == "__main__":
    main()
