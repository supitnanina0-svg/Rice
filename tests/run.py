#!/usr/bin/env python3
"""Compile small Rich programs and compare what they print."""
import os, subprocess, sys, tempfile

RICH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "rich")
# (name, program, expected to succeed, text that must appear)
CASES = [
    ("math", 'fn main() { print(7 / 2, 7 % 3, 2.5 * 2.0) }', True, "3 1 5"),
    ("strings", 'fn main() { let s = "ab" + str(12)\n print(s, len(s), substr(s, 1, 2), substr(s, 9, 9) == "", to_int("41") + 1) }',
     True, "ab12 4 b1 true 42"),
    ("each", 'fn main() { let a = [2; 4]\n let t = 0\n for x in a { t += x }\n print(t) }', True, "8"),
    ("struct", 'struct P { n: int }\nfn main() { let a = [P(1); 2]\n a[1].n += 4\n print(a[0].n, a[1].n) }', True, "1 5"),
    ("random", 'fn main() { let r = random(5)\n print(r >= 0 && r < 5, clock_ms() > 0) }', True, "true true"),
    ("bounds", 'fn main() { let a = [0; 2]\n print(a[2]) }', False, "index out of bounds"),
    ("div zero", 'fn main() { let z = 0\n print(1 / z) }', False, "division by zero"),
    ("type error", 'fn main() { let x = 1 + "a" }', False, 'let x = 1 + "a"'),
    ("typo", 'fn main() { let score = 1\n print(scroe) }', False, "did you mean 'score'?"),
]

failed = 0
with tempfile.TemporaryDirectory() as tmp:
    for name, program, ok, text in CASES:
        path = os.path.join(tmp, "t.rich")
        with open(path, "w") as fh:
            fh.write(program)
        r = subprocess.run([sys.executable, RICH, "run", path], capture_output=True, text=True, timeout=60)
        passed = (r.returncode == 0) == ok and text in r.stdout + r.stderr
        failed += not passed
        print("ok  " if passed else "FAIL", name, "" if passed else r.stdout + r.stderr)
print(f"{len(CASES) - failed}/{len(CASES)} passed")
sys.exit(1 if failed else 0)
