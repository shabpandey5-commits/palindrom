#!/usr/bin/env python3
"""
palindrome_finder.py

Find palindrome words in text from stdin or a file.

Usage examples:
  python palindrome_finder.py --file sample.txt
  echo "Madam, I'm Adam. level rotor civic" | python palindrome_finder.py
"""

import argparse
import re
import sys
from typing import List, Set

WORD_RE = re.compile(r"[A-Za-z0-9']+")

def normalize(word: str, keep_apostrophe: bool = False) -> str:
    if keep_apostrophe:
        cleaned = re.sub(r"[^A-Za-z0-9']", "", word)
    else:
        cleaned = re.sub(r"[^A-Za-z0-9]", "", word)
    return cleaned.lower()

def is_palindrome(s: str) -> bool:
    return s == s[::-1] and len(s) >= 2  # require length >=2

def find_palindrome_words(text: str, keep_apostrophe: bool = False, min_len: int = 2) -> List[str]:
    words = WORD_RE.findall(text)
    found: Set[str] = set()
    result: List[str] = []
    for w in words:
        norm = normalize(w, keep_apostrophe=keep_apostrophe)
        if len(norm) < min_len:
            continue
        if is_palindrome(norm) and norm not in found:
            found.add(norm)
            result.append(norm)
    return sorted(result)

def main():
    parser = argparse.ArgumentParser(description="Find palindrome words in text")
    parser.add_argument("--file", "-f", type=str, help="Read text from file instead of stdin")
    parser.add_argument("--min-len", type=int, default=2, help="Minimum palindrome length (default: 2)")
    parser.add_argument("--keep-apostrophe", action="store_true", help="Treat apostrophes as characters (e.g. don't remove them)")
    args = parser.parse_args()

    if args.file:
        try:
            with open(args.file, "r", encoding="utf-8") as fh:
                text = fh.read()
        except Exception as e:
            print(f"Error opening file: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        text = sys.stdin.read()

    palindromes = find_palindrome_words(text, keep_apostrophe=args.keep_apostrophe, min_len=args.min_len)

    if palindromes:
        print("Palindromic words found:")
        for p in palindromes:
            print(f"  {p}")
        print(f"\nTotal: {len(palindromes)}")
    else:
        print("No palindrome words found.")

if __name__ == "__main__":
    main()
