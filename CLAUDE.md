# Rice

Rice is a small language: Lua-style syntax with types, compiled to C. The whole compiler is the file `rice` (Python 3).
It is not Lua and it is new, so follow this file instead of assuming Lua behavior.

## Commands

- `python3 rice check file.rice` - check for errors (run this after every edit of a .rice file)
- `python3 rice run file.rice` - compile and run
- `python3 tests/run.py` - run the tests (run this after every change to `rice`)

## Writing Rice

```rice
type Player = { name: string, score: int }

function double(x: int): int
    return x * 2
end

local p = Player("rice", 0)
for i = 1, 10 do
    p.score += double(i)
end

local list = {3, 1, 2}
for i, x in ipairs(list) do
    print(i, x)
end
print(p.name .. " has " .. p.score, #list)
```

- Types: `int`, `float`, `string`, `bool`, `{T}` (array), and your own `type`.
- Function parameters and return values need types. Local types are inferred and fixed.
- Arrays start at 1 and have a fixed size. Make one with `{1, 2}` or `array(n, value)`.
- Functions cannot see top-level `local` variables; pass them as arguments.
- There are no keyed tables, `nil`, closures, methods, modules, or multiple returns.
- Extras: `continue`, `+=` `-=` `*=` `/=`.
- Built-ins: `print`, `input`, `tostring`, `int`, `float`, `array`, `math.sqrt`, `math.floor`, `math.random`, `sub`, `contains`, `starts_with`, `read_file`, `write_file`, `clock_ms`, `serve`.
- Server: `serve(8080, handle)` with `function handle(path: string): string`. Never pass `path` to `read_file` unchecked.
