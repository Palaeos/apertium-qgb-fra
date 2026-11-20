"""Score a mode against a gold TSV (source<TAB>gold | alt): exact-match rate and mean chrF
(character n-grams 1-6, beta 2; best over the gold alternatives). Free translations
(Towa Babel, Vanege) never match exactly, so chrF is their measure.
Usage: python3 test/score.py MODE GOLD.tsv [-v]"""
import subprocess
from concurrent.futures import ThreadPoolExecutor
import sys
from collections import Counter


def ngrams(text, n):
    text = " ".join(text.split())
    return Counter(text[i:i + n] for i in range(len(text) - n + 1))


def chrf(hyp, ref, max_n=6, beta=2.0):
    precs, recs = [], []
    for n in range(1, max_n + 1):
        h, r = ngrams(hyp, n), ngrams(ref, n)
        if not h or not r:
            continue
        overlap = sum((h & r).values())
        precs.append(overlap / sum(h.values()))
        recs.append(overlap / sum(r.values()))
    if not precs:
        return 0.0
    p, r = sum(precs) / len(precs), sum(recs) / len(recs)
    return 0.0 if p + r == 0 else (1 + beta ** 2) * p * r / (beta ** 2 * p + r)


mode, gold_path = sys.argv[1], sys.argv[2]
verbose = "-v" in sys.argv[3:]
rows = [l.rstrip("\n").split("\t", 1) for l in open(gold_path, encoding="utf-8")
        if l.strip() and not l.startswith("#")]


def translate(line):
    # one call per line: apertium -z passes -z on to the mode's python3 steps, which reject it
    return subprocess.run(["apertium", "-d", ".", mode], input=line + "\n",
                          capture_output=True, text=True).stdout


with ThreadPoolExecutor(8) as pool:
    out = list(pool.map(translate, (r[0] for r in rows)))
exact, scores = 0, []
for (s, golds), hyp in zip(rows, out):
    hyp = hyp.strip()
    alts = [g.strip() for g in golds.split("|")]
    best = max(chrf(hyp, g) for g in alts)
    exact += hyp in alts
    scores.append(best)
    if verbose:
        print(f"{best*100:5.1f}  {s}\n       {hyp}\n       {alts[0]}")
print(f"{mode} {gold_path}: exact {exact}/{len(rows)}, chrF {100*sum(scores)/len(scores):.1f}")
