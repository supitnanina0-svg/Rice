#!/usr/bin/env python3
"""Compile small Rich programs and compare what they print."""
import os, subprocess, sys, tempfile

RICH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "rich")
# (name, program, expected to succeed, text that must appear)
CASES = [
    ("top return", 'print("return;")\nreturn\nprint("no")', True, "return;"),
    ("math", 'print(7 // 2, 7 % 3, -7 // 2, -7 % 3, 7 / 2, 2 ^ 10, 1 + 2.5)', True, "3 1 -4 2 3.5 1024 3.5"),
    ("strings", 'local s = "ab" .. 12\nprint(s, #s, sub(s, 2, 3), sub(s, -2, -1), int("41") + 1, \'q?\')', True, "ab12 4 b1 12 42 q?"),
    ("loops", 'local t = 0\nfor i = 10, 1, -2 do t += i end\nfor i, x in ipairs({5, 6}) do t += i * x end\nfor x in {1, 2} do t += x end\nprint(t)', True, "50"),
    ("if", 'function f(n: int): string\n if n > 1 and not (n > 5) then return "mid" elseif n ~= 0 then return "other" else return "zero" end\nend\nprint(f(3), f(9), f(0))', True, "mid other zero"),
    ("type", 'type P = { n: int }\nlocal a = array(2, P(1))\na[2].n += 4\nprint(a[1].n, a[2].n)', True, "1 5"),
    ("comments", '--[[ long\ncomment ]] print(1) -- short', True, "1"),
    ("random", 'local r = math.random(3, 5)\nprint(r >= 3 and r <= 5, clock_ms() > 0)', True, "true true"),
    ("bounds", 'local a = {1, 2}\nprint(a[0])', False, "index out of bounds"),
    ("div zero", 'local z = 0\nprint(1 // z)', False, "division by zero"),
    ("type error", 'local x = 1 + "a"', False, 'local x = 1 + "a"'),
    ("typo", 'local score = 1\nprint(scroe)', False, "did you mean 'score'?"),
    ("missing end", 'if true then print(1)', False, "missing 'end'"),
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
