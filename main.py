# One Line: The Funniest Excuse for Being Late to Work — good-samaritan escalation.
# A concrete act of kindness (wedding cake, six flights) becomes the reason for
# lateness, and the payoff lands in parallel: the cake made it, punctuality did not.
# Specific objects + a setup that pays off in the last four words.
# Gate check: 112 characters (1-160 per the bounty, 1-500 per the sealed gate), one line.
import os

TEXT = "I stopped to help a man carry a wedding cake up six flights of stairs. The cake made it. My punctuality did not."

assert "\n" not in TEXT, "entry must be a single line"
assert 1 <= len(TEXT) <= 160, f"entry must be 1-160 chars, got {len(TEXT)}"
assert TEXT.endswith("My punctuality did not."), "entry must keep the cake setup and its parallel payoff"
assert not any(w in TEXT.lower() for w in ("traffic", "alarm", "overslept", "broke down")), "entry must dodge the four cliches"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(f"Wrote entry.txt, {len(TEXT)} chars")
