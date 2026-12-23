import os
import sys

# Squares of 1000-digit integers summed over 500k terms stay under
# 2006 digits, but raise the conversion cap anyway for safety.
sys.set_int_max_str_digits(100000)

in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(in_dir)[0]
with open(in_dir + "/" + name, "rb") as f:
    data = f.read()

total = 0
for token in data.split():
    # Evenness is decided by the last digit; skip int() for odds.
    if token[-1:] in b"02468":
        value = int(token)
        total += value * value

os.makedirs(out_dir, exist_ok=True)
with open(out_dir + "/" + name[:-2] + "out", "w") as f:
    f.write(str(total) + "\n")
