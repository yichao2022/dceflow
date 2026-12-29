import argparse

from . import __version__


def main() -> None:
    p = argparse.ArgumentParser(prog="dceflow")
    p.add_argument("--version", action="version", version=__version__)
    # ponytail: subcommands (ingest/ladder/wtp/cea) land with the io module;
    # upgrade path: one subcommand per pipeline stage.
    p.parse_args()
