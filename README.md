# Rich

A small programming language: Lua-style syntax with types, compiled to C and then to native code.

## Usage

Requires Python 3 and gcc or clang (Linux, macOS, or Termux).

```
python3 rich run examples/hello.rich      # compile and run
python3 rich build examples/hello.rich    # build a binary
python3 rich check examples/hello.rich    # check for errors only
python3 rich emit examples/hello.rich     # show the generated C code
python3 rich bench bench/fib.rich         # best time of 5 runs
python3 rich new app --server             # create a starter program
python3 rich serve my_site 8000           # host a folder of static files
python3 rich version
python3 rich help
```

## Servers

```
function handle(path: string): string
    if path == "/" then
        return "<h1>Hello</h1>"
    end
    return "not found: " .. path
end

serve(8080, handle)
```

Try it with `python3 rich run examples/server.rich`, then open http://127.0.0.1:8080.

- The server also prints `http://app.namehost.localhost:8080`. It works only on the same device, in browsers that resolve `*.localhost` (such as Chrome). Change `app` with `RICH_NAME=mysite`.
- Only your own device can connect by default. To allow others on your network, run with `RICH_HOST=0.0.0.0` (for `rich serve`, add `--public`).
- `serve()` handles GET only, one request at a time, and always answers 200. A panic stops the server.
- `path` comes from the visitor. Do not pass it to `read_file` as is, or visitors can read your files.
- This is for learning and small projects, not for the open internet.

## The language (v0.4)

```
type Player = { name: string, score: int }

function double(x: int): int
    return x * 2
end

local p = Player("rich", 0)
for i = 1, 10 do
    p.score += double(i)
end

local list = {3, 1, 2}
for i, x in ipairs(list) do
    print(i, x)
end
print(p.name .. " has " .. p.score, #list)
```

Like Lua: `local`, `function`/`end`, `if`/`elseif`, `while`, `for i = a, b, step`, `and`/`or`/`not`, `~=`, `..`, `#`, `//`, `^`, arrays start at 1.

Different from Lua:

- Types are fixed. Function parameters and return values need types (`int`, `float`, `string`, `bool`, `{T}`, your own `type`).
- No tables with keys, `nil`, closures, metatables, or multiple returns. Existing Lua programs will not run.
- Functions cannot see the top-level `local` variables; pass them as arguments.
- Arrays have a fixed size.
- Extras: `continue`, `+=` `-=` `*=` `/=`.

Built-ins: `print`, `input`, `tostring`, `int`, `float`, `array(n, value)`, `math.sqrt`, `math.floor`, `math.random`, `sub`, `contains`, `starts_with`, `read_file`, `write_file`, `clock_ms`, `serve`.

Run the tests with `python3 tests/run.py`. A game to try: `python3 rich run examples/guess.rich`.

## Not there yet

- Memory is only freed after each server request (no general free/GC)
- No modules, enums, or methods
- No borrow checker: arrays are shared by reference

## Benchmarks

Best of 5 runs on one Linux cloud machine (gcc 13 `-O3` vs `rustc -C opt-level=3`, both with `target-cpu=native`). Sources are in `bench/`.

| Test | Rich | Rust |
|---|---|---|
| recursive fib(38) | 0.061s | 0.115s |
| sieve of 50 million | 0.263s | 0.251s |

Results will differ on other machines. Two small tests do not mean Rich is always as fast as Rust.

## Credits

Made by Claude and name66666666666664.
