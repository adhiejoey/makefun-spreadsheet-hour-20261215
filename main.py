#!/usr/bin/env python3
"""Write the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (stdlib only, deterministic)."""
import os

# The entry: one spill formula, a worked example, and an error checklist.
ENTRY_LINES = [
    "Paste once in D2 (Google Sheets); it spills down:",
    '=MAP(A2:A500,B2:B500,SEQUENCE(500),LAMBDA(id,fare,r,IF(id="","",IF(COUNTIF(A$2:INDEX(A:A,r+1),id)>1,"DUPLICATE - skip",IFERROR(VALUE(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(fare&"","Rp",""),".","")," ",""))*0.8,"check fare")))))',
    "Flags repeat order IDs; pays net fare after 20% commission, text fares included.",
    "",
    "EXAMPLE (A=Order ID, B=Fare as exported -> D):",
    "GF-101 | 25000     -> 20000",
    "GF-102 | Rp30.000  -> 24000",
    "GF-101 | 25000     -> DUPLICATE - skip",
    "GF-103 | (blank)   -> check fare",
    'GF-104 | " 15000 " -> 12000',
]
ENTRY_LINES += [
    "",
    "USE IT nightly vs the payout screen; set 0.8 to your keep-rate (0.85 = 15% cut).",
    "",
    "ERROR CHECKLIST:",
    "- #REF!: clear D3:D500, the spill needs room.",
    '- Stripping "." assumes Rp thousands; decimal fares: delete that SUBSTITUTE.',
    '- IDs match exactly: "GF-101 " (trailing space) is not a duplicate.',
    "- Over 500 rows: raise all three 500s together.",
    "- Excel needs Microsoft 365 for MAP/LAMBDA, else #NAME?.",
]
ENTRY = "\n".join(ENTRY_LINES)


def main():
    # Grader sets MAKEFUN_OUTPUT_DIR; local runs fall back to /output or ./output.
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)  # stdout mirrors entry.txt for the sample check


if __name__ == "__main__":
    main()
