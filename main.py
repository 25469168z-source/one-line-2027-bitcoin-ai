# One Line for 2027: Bitcoin and AI - original checkable prediction
# A dated price level plus the mechanism: end of 2027 can prove it right or wrong.
import os

PREDICTION = "By December 31, 2027, Bitcoin will close above $100,000, and most of the buying that got it there will have been done by AI agents, not people."
OUTPUT_PATH = "/output/entry.txt"

def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PREDICTION)

if __name__ == "__main__":
    main()
