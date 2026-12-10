"""Input handling shared by ski.py, flood.py and kruskal.py.

Each program reads its input from a file named on the command line, or from
standard input redirected from a file. It never asks the user for input: if
there is no file name and nothing is redirected, it stops with a message.
Invalid input gets one "Error: ..." line and exit code 1, never a traceback.
"""
import sys


class InputError(Exception):
    """The input is invalid. The message says what is wrong."""


def read_input(args, example):
    """Return the input as bytes: the file named in args, or else standard input.

    example is a command to show if there is no input at all.
    A UTF-8 byte order mark, which some Windows editors add, is removed.
    """
    files = [arg for arg in args if not arg.startswith("--")]
    if len(files) > 1:
        raise InputError(f"give at most one input file, for example:  {example}")
    if files:
        try:
            with open(files[0], "rb") as f:
                data = f.read()
        except OSError as error:
            raise InputError(f"cannot read {files[0]}: {error.strerror}") from None
    elif sys.stdin is None or sys.stdin.isatty():
        raise InputError(f"no input. Give a file name or redirect a file, for example:  {example}")
    else:
        data = sys.stdin.buffer.read()
    return data[3:] if data.startswith(b"\xef\xbb\xbf") else data


def to_int(token, what):
    """Return the integer written in token (bytes or str), or raise InputError naming what it is."""
    try:
        return int(token)
    except ValueError:
        text = token.decode("utf-8", "replace") if isinstance(token, bytes) else token
        raise InputError(f"{what} must be an integer, but it is {text!r}") from None


def run(main):
    """Call main(); turn an InputError into an "Error: ..." line and exit code 1."""
    try:
        main()
    except InputError as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)
