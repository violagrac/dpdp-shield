import argparse
import json
import re
import sys
import unicodedata
from collections import Counter

PATTERNS = {
    "EMAIL": r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+",
    "UPI": r"[\w.+-]+@[a-zA-Z][\w-]*",
    "PAN": r"[a-zA-Z]{5}\d{4}[a-zA-Z]",
    "AADHAAR": r"\d{4}[ -]?\d{4}[ -]?\d{4}",
    "PHONE": r"(?:\+?91[ -]?)?[6-9](?:[ -]?\d){9}",
}
RULE = re.compile("|".join(
    rf"(?<!\w)(?P<{kind}>{pattern})(?!\w)" for kind, pattern in PATTERNS.items()
))


def redact(text):
    clean = "".join(str(unicodedata.decimal(c)) if c.isdecimal() else c
                    for c in text if unicodedata.category(c) != "Cf")
    counts = Counter()

    def replace(match):
        kind = match.lastgroup
        counts[kind] += 1
        return f"[{kind}_{counts[kind]}]"

    return RULE.sub(replace, clean), dict(counts)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--stdin", action="store_true", help="Read text from stdin")
    args = parser.parse_args()
    sample = ("Mera PAN ABCDE0000X hai. फोन +91 ९०००० ०००००, "
              "UPI demo@bank aur ID 0000-0000-0000.")
    masked, totals = redact(sys.stdin.read() if args.stdin else sample)
    print(masked)
    print(json.dumps(totals, sort_keys=True))
