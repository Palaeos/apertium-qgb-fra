"""After generation (fra→qgb): every sentence starts with a capital (a line that
fra-qgb-sentcase.py marked [NOCAP] keeps its first letter), and there is no space before
punctuation (French writes "Quoi ?"; Globasa writes "Keto?"). Adapted from apertium-qgb-spa's
spa-qgb-postformat.py without its ¿/¡ handling and its kam insertion: French yes/no questions
are marked in the source (est-ce que, inversion), and a bare "?" fragment ("... mais ?") must
not get kam. Reads and writes the Apertium stream after the post-generator."""
import re
import sys

NOCAP = "[NOCAP]"


def capitalise(text):
    """Capitalise each sentence start: the start of a line, and after . ! ? (plus closing/
    opening quotes and blanks), unless the line was marked [NOCAP]."""
    out = []
    for line in text.split("\n"):
        keep = line.lstrip().startswith(NOCAP)
        line = line.replace(NOCAP, "")
        line = re.sub(r'((?<![.…])[.!?](?![.…])["”»]?(?:\s|\[[^\]]*\])+["“«]?)(\W*?)([^\W\d_])',
                      lambda m: m[1] + m[2] + m[3].upper(), line)
        if not keep:
            line = re.sub(r'^((?:\s|\[[^\]]*\]|["“«(])*)([^\W\d_])',
                          lambda m: m[1] + m[2].upper(), line, count=1)
        out.append(line)
    return "\n".join(out)


def process(text):
    text = re.sub(r"[ \t  ]+(?=[.,;:!?…](?:\s|$|\[|[.,;:!?…\"”»)]))", "", text)
    return capitalise(text)


data = sys.stdin.read()
sys.stdout.write("\0".join(process(chunk) for chunk in data.split("\0")))
