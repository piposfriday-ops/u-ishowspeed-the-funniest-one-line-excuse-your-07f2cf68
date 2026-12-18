# Umbrella's excuse: three gusts, inside-out, two ribs snapped, taxi-floor retirement.
# It speaks for itself, in first person, like an employee quitting mid-shift.
# The rain finishing the shift is the punchline the ribs set up.
# Vanishing, reframed as resignation with injuries.
import os

LINE = "I didn't vanish — after three gusts turned me inside-out and snapped two ribs, I retired to a taxi floor and let the rain finish the shift you hired me for."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
