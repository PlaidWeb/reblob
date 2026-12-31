""" reblob CLI """

import argparse
import logging
from pathlib import Path

from . import __version__, convert

LOG_LEVELS = [logging.ERROR, logging.WARNING, logging.INFO, logging.DEBUG]


def parse_args(*args):
    """ Parse the arguments for the command """
    parser = argparse.ArgumentParser(
        description="Quote and link to a webpage in a Markdown entry",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    parser.add_argument('--version', action='version',
                        version="%(prog)s " + __version__.__version__)
    parser.add_argument("-v", action="count",
                        help="increase output verbosity",
                        default=0)
    parser.add_argument('-o', '--output', metavar='FILE', default='-',
                        help="write Markdown to FILE (- for stdout)")

    parser.add_argument('url', type=str, nargs='+',
                        help="The original page URLs")

    return parser.parse_args(*args)


def main():
    """ entry point """
    args = parse_args()
    logging.basicConfig(level=LOG_LEVELS[min(
        args.v, len(LOG_LEVELS) - 1)])

    if args.output == '-':
        for url in args.url:
            print(convert(url))
        return

    # Finish all conversions before overwriting an existing file.
    markdown = ''.join(convert(url) + '\n' for url in args.url)
    try:
        Path(args.output).write_text(markdown, encoding='utf-8')
    except OSError as error:
        raise SystemExit(f"reblob: {error}") from error


if __name__ == '__main__':
    main()
