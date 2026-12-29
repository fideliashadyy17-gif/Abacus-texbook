#!/usr/bin/env python3
"""Verify every dictation (listening script) in the old AICB collection.

Simulates the 1:4 soroban rod by rod. Each move on a rod is classified as
DIRECT, COMPLEMENT_TO_5 (C5) or COMPLEMENT_TO_10 (C10) following the named
formulas of the collection. Compares the required techniques with the
technique scope taught at that point of the progression.
"""
import fitz
import re
import json
import os
from collections import Counter

ROOT = "_travail/ancienne_collection/OAK File"

# ---------------- soroban simulation ----------------

def beads(v):
    """Return (upper, lower) bead state for a rod value v in 0..9."""
    if v >= 5:
        return (1, v - 5)
    return (0, v)

def classify_add(v, k):
    """Classify adding k (1..9) on a rod showing value v (0..9).
    Naming follows the collection's formulas:
      DIRECT : lower beads toward beam (components available)
      C5     : +k = +5 - (5-k), no carry (k<=4, upper bead used)
      C10    : +k = +10 - (10-k), carry to next rod
    """
    u, l = beads(v)
    if l + k <= 4:
        return "DIRECT"                # lower beads toward beam
    if k == 5 and u == 0:
        return "DIRECT"                # activate the upper bead
    if v + k <= 9:
        if k >= 6:
            return "DIRECT"            # +k = +5 + (k-5): upper + remaining lower
        return "C5"                    # +k = +5 - (5-k)
    return "C10"                       # +k = +10 - (10-k), carry

def classify_sub(v, k):
    """Classify subtracting k (1..9) on a rod showing value v (0..9).
      DIRECT : lower beads away from beam
      C5     : -k = -5 + (5-k), no borrow (k<=4, upper bead used)
      C10    : -k = -10 + (10-k), borrow from next rod
    """
    u, l = beads(v)
    if l >= k:
        return "DIRECT"                # lower beads away from beam
    if v - k >= 0:
        if k == 5 and u == 1:
            return "DIRECT"            # remove the upper bead
        if k <= 4:
            return "C5"                # -k = -5 + (5-k)
        return "DIRECT"                # k>=6: remove upper + (k-5) lower
    return "C10"                       # -k = -10 + (10-k), borrow

def simulate(start, terms):
    """start: int; terms: list of (sign, value).
    Returns (moves, final_value) where moves is a list of
    (term_index, sign, value, rod, technique, rod_value_before)."""
    state = {}   # rod -> value 0..9
    d = start
    r = 0
    while d > 0:
        state[r] = d % 10
        d //= 10
        r += 1
    if not state:
        state[0] = 0

    moves = []
    for ti, (sign, val) in enumerate(terms):
        v = val
        rod = 0
        while True:
            digit = v % 10
            v //= 10
            if digit == 0:
                if v == 0 and rod > 0:
                    break
                rod += 1
                continue
            cur = state.get(rod, 0)
            if sign == "+":
                tech = classify_add(cur, digit)
                new_v = cur + digit
                if new_v >= 10:
                    state[rod] = new_v - 10
                    # propagate carry (bounded)
                    rr = rod + 1
                    for _ in range(30):
                        nxt = state.get(rr, 0) + 1
                        if nxt >= 10:
                            state[rr] = nxt - 10
                            rr += 1
                        else:
                            state[rr] = nxt
                            break
                else:
                    state[rod] = new_v
            else:
                tech = classify_sub(cur, digit)
                new_v = cur - digit
                if new_v < 0:
                    state[rod] = new_v + 10
                    # propagate borrow (bounded)
                    rr = rod + 1
                    exhausted = False
                    for _ in range(12):
                        nxt = state.get(rr, 0) - 1
                        if nxt < 0:
                            state[rr] = nxt + 10
                            rr += 1
                        else:
                            state[rr] = nxt
                            break
                    else:
                        # borrow chain exhausted: invalid item
                        return moves, None
                else:
                    state[rod] = new_v
            moves.append((ti, sign, val, rod, tech, cur))
            rod += 1
            if v == 0:
                break
        if v == 0:
            continue

    final = 0
    for r in sorted(state):
        final += state[r] * (10 ** r)
    return moves, final

# ---------------- parsing ----------------

def parse_scripts(text):
    blocks = []
    for m in re.finditer(r"Key\s*\n", text):
        rest = text[m.end():]
        pat = re.compile(r"(\d+)\s*\n([^\n]+)\n(-?\d+)\s*\n")
        pos = 0
        found = []
        while True:
            mm = pat.search(rest, pos)
            if not mm:
                break
            no = int(mm.group(1))
            script = mm.group(2).strip()
            ans = int(mm.group(3))
            if 1 <= no <= 20:
                found.append((no, script, ans))
            pos = mm.end()
        if found:
            blocks.append(found)
    return blocks

def parse_terms(script):
    parts = [p.strip() for p in script.split(",")]
    try:
        start = int(parts[0])
    except ValueError:
        return None, None
    terms = []
    for p in parts[1:]:
        p = p.strip().lower()
        m = re.match(r"(plus|minus|add|subtract)\s*(\d+)", p)
        if not m:
            return None, None
        word, val = m.group(1), int(m.group(2))
        terms.append(("+" if word in ("plus", "add") else "-", val))
    return start, terms

def process(path, allowed_map):
    doc = fitz.open(path)
    results = []
    current_module = None
    for i in range(doc.page_count):
        text = doc[i].get_text()
        mmod = re.search(r"•\s*MODULE\s*(\d+)", text)
        if mmod:
            current_module = int(mmod.group(1))
        for block in parse_scripts(text):
            for no, script, ans in block:
                start, terms = parse_terms(script)
                if start is None:
                    continue
                moves, final = simulate(start, terms)
                required = sorted({m[4] for m in moves})
                allowed = allowed_map.get(current_module, set())
                results.append({
                    "page": i + 1, "module": current_module, "no": no,
                    "script": script, "answer": ans, "final": final,
                    "answer_ok": final == ans,
                    "required": required,
                    "ok": set(required) <= allowed,
                    "moves": [{"term": m[0], "sign": m[1], "val": m[2],
                               "rod": m[3], "tech": m[4], "before": m[5]}
                              for m in moves],
                })
    doc.close()
    return results

def main():
    plan = {
        "F0": (os.path.join(ROOT, "G2 TO G3/10A_AICB_F0_Foundation_Continuation_Teacher_Manual.pdf"),
               {2: {"DIRECT"}, 3: {"DIRECT"}}),
        "C1": (os.path.join(ROOT, "G4/10B_AICB_C1_Core_Teacher_Manual.pdf"),
               {1: {"DIRECT", "C5"}, 2: {"DIRECT", "C5"},
                3: {"DIRECT", "C5", "C10"}}),
    }
    out = {}
    for level, (path, allowed_map) in plan.items():
        results = process(path, allowed_map)
        out[level] = results
        total = len(results)
        bad_tech = [r for r in results if not r["ok"]]
        bad_ans = [r for r in results if r["final"] is not None and not r["answer_ok"]]
        print(f"== {level}: {total} dictation items")
        print(f"   technique violations: {len(bad_tech)}")
        print(f"   answer mismatches:    {len(bad_ans)}")
        tech_counter = Counter(t for r in results for t in r["required"])
        print(f"   techniques required: {dict(tech_counter)}")
        for mod in sorted({r["module"] for r in results}):
            mi = [r for r in results if r["module"] == mod]
            mb = [r for r in mi if not r["ok"]]
            print(f"   module {mod}: {len(mi)} items, {len(mb)} violations")
        print("   sample violations:")
        for r in bad_tech[:8]:
            print(f"     p{r['page']} M{r['module']} #{r['no']}: {r['script']} -> {r['final']} (key {r['answer']}) requires {r['required']}")
    with open("_travail/dictation_results.json", "w") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main()
