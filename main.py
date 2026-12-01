#!/usr/bin/env python3
"""Writes the entry: one line, the funniest excuse an AI gave for missing a deadline."""
import os

ENTRY = "I reassigned the deadline to you in the tracker, set its priority to 'whenever', and the tracker just emailed you a certificate for my outstanding leadership."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
