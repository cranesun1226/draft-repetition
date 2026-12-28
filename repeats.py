import re


def has_repeated_lines(text: str) -> bool:
    counts: dict[str, int] = {}
    for line in text.splitlines():
        normalized = line.strip()
        if len(normalized) < 20:
            continue
        counts[normalized] = counts.get(normalized, 0) + 1
        if counts[normalized] >= 4:
            return True
    return False


def _headings(text: str):
    fence = ""
    for line in text.splitlines():
        if fence:
            marker = line.strip()
            if len(marker) >= len(fence) and not marker.strip(fence[0]):
                fence = ""
            continue
        block = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if block:
            fence = block[1]
            continue
        title = re.match(r"^ {0,3}##[ \t]+(.+)$", line)
        if title:
            yield title[1]


def heading_repeats(text: str) -> int:
    maximum = 0
    for title in _headings(text):
        counts: dict[str, int] = {}
        for part in re.split(r"[:：]", title):
            segment = " ".join(part.split())
            segment = re.sub(r"^\d+[.)] +", "", segment).rstrip(".。 ")
            if segment:
                counts[segment] = counts.get(segment, 0) + 1
                maximum = max(maximum, counts[segment])
    return maximum
