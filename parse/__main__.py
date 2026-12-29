"""Run the converter with python -m parse, without Django."""

import argparse

from .converter import add_arguments, convert


def main():
    parser = argparse.ArgumentParser(description='Convert a Toggl CSV to Luna hours.')
    add_arguments(parser)
    args = parser.parse_args()
    convert(args.in_csv, args.out_csv)


if __name__ == '__main__':
    main()
