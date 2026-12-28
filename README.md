# Rich

A small programming language: Rust-like syntax, but simpler, compiled to C and then to native code.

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
fn handle(path: str) -> str {
    if path == "/" {
        return "<h1>Hello</h1>"
    }
    return "not found: " + path
}

fn main() {
    serve(8080, handle)
}
```

Try it with `python3 rich run examples/server.rich`, then open http://127.0.0.1:8080.

- The server also prints `http://app.namehost.localhost:8080`. It works only on the same device, in browsers that resolve `*.localhost` (such as Chrome). Change `app` with `RICH_NAME=mysite`.
- Only your own device can connect by default. To allow others on your network, run with `RICH_HOST=0.0.0.0` (for `rich serve`, add `--public`).
- `serve()` handles GET only, one request at a time, and always answers 200. A panic stops the server.
- `path` comes from the visitor. Do not pass it to `read_file` as is, or visitors can read your files.
- This is for learning and small projects, not for the open internet.

## The language (v0.3)

```
struct Player { name: str, score: int }

fn double(x: int) -> int {
    return x * 2
}

fn main() {
    let p = Player("rich", 0)
    for i in 0..10 {
        p.score += double(i)
    }
    let a = [0; 5]          // array: initial value; length
    a[0] = len(a)
    print(p.name, p.score, a[0])
}
```

- Types: `int` (64-bit), `float`, `bool`, `str`, `[T]`, structs
- Variable types are inferred; every `let` is mutable
- `if` / `else`, `while`, `for i in a..b`, `for x in array`, `break`, `continue`
- Built-ins: `print`, `len`, `int`, `float`, `sqrt`, `str`, `input`, `contains`, `starts_with`, `read_file`, `write_file`, `serve`, `substr`, `to_int`, `random`, `clock_ms`\n- Join strings with `+`
- Array bounds and division by zero are checked at runtime
- Semicolons are optional

Run the tests with `python3 tests/run.py`. A game to try: `python3 rich run examples/guess.rich`.

## Not there yet

- Memory is only freed after each server request (no general free/GC)
- No modules, enums, or methods
- No borrow checker: arrays are shared by reference

## Benchmarks

Best of 5 runs on one Linux cloud machine (gcc 13 `-O3` vs `rustc -C opt-level=3`, both with `target-cpu=native`). Sources are in `bench/`.

| Test | Rich | Rust |
|---|---|---|
| recursive fib(38) | 0.072s | 0.133s |
| sieve of 50 million | 0.309s | 0.289s |

Results will differ on other machines. Two small tests do not mean Rich is always as fast as Rust.

## Credits

Made by Claude and name66666666666664.
