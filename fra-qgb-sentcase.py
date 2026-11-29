"""Lowercase the first lemma of each sentence (unless it is a proper noun), so that a
sentence-initial capital does not travel with a word the transfer moves (clitics,
deleted articles, inversion, optative que, wh-in-situ). Copied from apertium-qgb-spa. The post-format step capitalises sentence starts
again; a line that starts in lowercase (a fragment such as "gato limpio") is marked
[NOCAP] at its very start (the only blank position rtx never reorders).
Reads and writes the Apertium stream after apertium-pretransfer."""
import re
import sys

LU = re.compile(r"(\^)((?:\\.|[^$\\])*)(\$)")


def process(text):
    out, pos, start, line_start = [], 0, True, True
    for m in LU.finditer(text):
        blank = text[pos:m.start()]
        if "\n" in blank.replace("\\n", ""):
            start = line_start = True
        out.append(blank)
        body = m[2]
        if start and not body.startswith(("<", "*")) and "<sent>" not in body \
                and "<cm>" not in body:
            if body[:1].islower() and line_start:
                out.append("[NOCAP]")
            elif "<np>" not in body:
                body = body[:1].lower() + body[1:]
            start = line_start = False
        if "<sent>" in body:
            start = True
        out.append("^" + body + "$")
        pos = m.end()
    out.append(text[pos:])
    return "".join(out)


data = sys.stdin.read()
sys.stdout.write("\0".join(process(chunk) for chunk in data.split("\0")))
