import sys

from .core import show

HELP = """
MicroCIDR v0.1

Usage

python3 -m microcidr <CIDR>

Example

python3 -m microcidr 10.0.0.0/16
"""

def main():

    args = sys.argv[1:]

    if not args:
        print(HELP)
        return

    show(args[0])
