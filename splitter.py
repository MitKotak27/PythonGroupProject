import re

# Splits one message into separate complaints on new lines, ';', full stops,
# and the words "also", "additionally", or "and also".
SPLIT_PATTERN = re.compile(
    r"[\n;]+|\.\s+|\s+(?:and also|also|additionally)\s+",
    re.IGNORECASE,
)


def split_complaints(text):
    parts = [p.strip(" .,") for p in SPLIT_PATTERN.split(text)]
    return [p for p in parts if len(p) > 3]
