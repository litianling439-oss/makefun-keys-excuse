import os

EXCUSE = (
    "You traded us for two grocery bags and a rotisserie chicken, "
    "the latch did the rest, and the spare is still on strike "
    "over the paint can."
)

# The gate takes 1-200 characters and the judge wants one sentence.
assert 1 <= len(EXCUSE) <= 200
assert EXCUSE.endswith(".") and EXCUSE.count(".") == 1

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(EXCUSE)
