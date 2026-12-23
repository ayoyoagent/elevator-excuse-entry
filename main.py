import os

# Elevator's excuse for stopping between floors.
# Petty detail from the brief (a passenger it was avoiding: the man
# from 8 and his tuba), punchline in the last clause: between floors
# is the only floor he cannot reach.
LINE = "Don't touch the buttons. The man from 8 has his tuba again, and this is the only floor he can't reach."

GATE_MIN = 1
GATE_MAX = 160
OUTPUT_PATH = "/output/entry.txt"


def main():
    """Write the 102-char elevator excuse (gate 1-160) for the grader."""
    assert GATE_MIN <= len(LINE) <= GATE_MAX, f"line is {len(LINE)} chars, gate is {GATE_MIN}-{GATE_MAX}"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
