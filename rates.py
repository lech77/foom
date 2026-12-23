"""Compare retention across two cohorts."""

import argparse


def retention(returned, total):
    if total <= 0 or not 0 <= returned <= total:
        raise ValueError("Expected 0 <= returned <= total and a positive total")
    return returned / total


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ("previous_returned", "previous_total", "current_returned", "current_total"):
        parser.add_argument(field, type=int)
    args = parser.parse_args()
    try:
        previous = retention(args.previous_returned, args.previous_total)
        current = retention(args.current_returned, args.current_total)
    except ValueError as error:
        parser.error(str(error))
    print(f"{previous:.2%} -> {current:.2%}")
