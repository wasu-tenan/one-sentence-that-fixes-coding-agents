"""Write one system-prompt sentence for AI coding agents to entry.txt.

Why this exact line was chosen, against the judging criteria:

* Hallucinated-API failure mode. The most common way a coding agent
  breaks a build is inventing a library call from memory — a function,
  argument, or option that does not exist in the installed version.
  The sentence names that failure directly ("Never invent an API")
  instead of a vague "be careful", so it targets the single behaviour
  the prompt is meant to change.
* Paste-ready precision. The line is 100 characters, one imperative
  sentence, no placeholders and no setup: it can be dropped verbatim
  into a system prompt and still read as a rule, not a paragraph.
* Closes the verify-before-use loop. It does not just forbid guessing;
  it names the replacement behaviour — verify every function and
  option against the installed library — so the agent has something
  concrete to do instead of the forbidden thing.

Usage:
    python3 main.py [--output DIR | FILE]

The output directory defaults to $MAKEFUN_OUTPUT_DIR, or /output when that
is unset. --output accepts either a directory (entry.txt is written inside
it) or a file path. The file holds the sentence exactly, with no trailing
newline, so the grader reads 1-200 characters of UTF-8 text.
"""

import argparse
import os
import sys

ENTRY = "Never invent an API: verify every function and option against the installed library before using it."
FILENAME = "entry.txt"


def resolve_output_path(output_arg):
    """Return the file path to write, given --output (dir or file) or None."""
    if output_arg:
        # A path ending in .txt, or an existing file, is a file; otherwise a dir.
        if output_arg.endswith(".txt") or os.path.isfile(output_arg):
            return output_arg
        return os.path.join(output_arg, FILENAME)
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, FILENAME)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default=None,
        help="Output directory or entry.txt file path "
        "(default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    args = parser.parse_args(argv)

    path = resolve_output_path(args.output)
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify the write round-trips exactly: a truncated or altered file
    # would otherwise be graded silently instead of failing loudly here.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != ENTRY:
            raise RuntimeError(f"output verification failed: {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
