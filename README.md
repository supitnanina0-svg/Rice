# Rich

A small programming language: Rust-like syntax, but simpler, compiled to C and then to native code.

## Usage

Requires Python 3 and gcc or clang.

```
./rich run examples/hello.rich      # compile and run
./rich build examples/hello.rich    # build a binary
./rich emit examples/hello.rich     # show the generated C code
```

## The language (v0.1)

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
- `if` / `else`, `while`, `for i in a..b`, `break`, `continue`
- Built-ins: `print`, `len`, `int`, `float`, `sqrt`
- Array bounds and division by zero are checked at runtime
- Semicolons are optional

## Not there yet

- Array memory is never freed (no free/GC)
- No string concatenation, modules, enums, or methods
- No borrow checker: arrays are shared by reference

## Benchmarks

Best of 5 runs on one Linux cloud machine (gcc 13 `-O3` vs `rustc -C opt-level=3`, both with `target-cpu=native`). Sources are in `bench/`.

| Test | Rich | Rust |
|---|---|---|
| recursive fib(38) | 0.072s | 0.133s |
| sieve of 50 million | 0.309s | 0.289s |

Results will differ on other machines. Two small tests do not mean Rich is always as fast as Rust.
