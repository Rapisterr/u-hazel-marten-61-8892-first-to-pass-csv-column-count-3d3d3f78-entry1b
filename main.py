import os
import re

# A quoted span: an opening quote, then any mix of non-quote bytes and
# doubled quotes (which stay inside), then a closing quote or end of line
# (an unclosed quote holds to the line end). Removing every quoted span
# leaves exactly the commas that sit outside quotes. The pattern never
# crosses a line feed, so the quote flag resets on each line.
QUOTED = re.compile(rb'"(?:[^"\n]|"")*(?:"|$)', re.MULTILINE)


def count_fields(line):
    if 34 not in line:
        return line.count(44) + 1
    return QUOTED.sub(b"", line).count(44) + 1


def process(data):
    if not data:
        return b""
    cleaned = QUOTED.sub(b"", data)
    if cleaned.endswith(b"\n"):
        lines = cleaned[:-1].split(b"\n")
    else:
        lines = cleaned.split(b"\n")
    counts = [line.count(44) + 1 for line in lines]
    return ("\n".join(map(str, counts)) + "\n").encode("ascii")


def main():
    try:
        names = sorted(name for name in os.listdir("/input") if name.endswith(".in"))
    except OSError:
        names = []
    os.makedirs("/output", exist_ok=True)
    if not names:
        return
    name = names[0]
    with open(os.path.join("/input", name), "rb") as handle:
        data = handle.read()
    with open(os.path.join("/output", name[:-3] + ".out"), "wb") as handle:
        handle.write(process(data))


if __name__ == "__main__":
    main()
