<p align="center"><img src="assets/icon.svg" alt="Rice icon" width="128"></p>

# Rice

A small programming language: Lua-style syntax with types, compiled to C and then to native code.

## Tutorial

Get the code first:

```
git clone https://github.com/supitnanina0-svg/Rice
cd Rice
```

On Android, use Termux and run `pkg install python clang git` before that. There, type `python` instead of `python3`.

**1. Hello.** Create `app.rice` (for example with `nano app.rice`):

```rice
print("hello, Rice")
```

Run it with `python3 rice run app.rice`.

**2. Variables, loops, and if.** Replace the file with:

```rice
local total = 0
for i = 1, 10 do
    total += i
end

if total > 50 then
    print("big: " .. total)
else
    print("small: " .. total)
end
```

**3. Functions and arrays.** Parameters and return values need types:

```rice
function biggest(list: {int}): int
    local best = list[1]
    for x in list do
        if x > best then
            best = x
        end
    end
    return best
end

print(biggest({3, 9, 4}))
```

**4. Ask the user.**

```rice
local name = input("your name: ")
print("hi " .. name)
```

**5. A web server.** Run it, open http://127.0.0.1:8080, and stop it with Ctrl+C.

```rice
function handle(path: string): string
    return "<h1>My Rice site</h1>"
end

serve(8080, handle)
```

## Usage

Requires Python 3 and gcc or clang (Linux, macOS, or Termux).

```
python3 rice run examples/hello.rice      # compile and run
python3 rice build examples/hello.rice    # build a binary
python3 rice check examples/hello.rice    # check for errors only
python3 rice emit examples/hello.rice     # show the generated C code
python3 rice bench bench/fib.rice         # best time of 5 runs
python3 rice new app --server             # create a starter program
python3 rice serve my_site 8000           # host a folder of static files
python3 rice version
python3 rice help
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

Try it with `python3 rice run examples/server.rice`, then open http://127.0.0.1:8080.

- The server also prints `http://app.namehost.localhost:8080`. It works only on the same device, in browsers that resolve `*.localhost` (such as Chrome). Change `app` with `RICE_NAME=mysite`.
- Only your own device can connect by default. To allow others on your network, run with `RICE_HOST=0.0.0.0` (for `rice serve`, add `--public`).
- `serve()` handles GET only, one request at a time, and always answers 200. A panic stops the server.
- `path` comes from the visitor. Do not pass it to `read_file` as is, or visitors can read your files.
- This is for learning and small projects, not for the open internet.

## The language (v0.4)

```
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

Like Lua: `local`, `function`/`end`, `if`/`elseif`, `while`, `for i = a, b, step`, `and`/`or`/`not`, `~=`, `..`, `#`, `//`, `^`, arrays start at 1.

Different from Lua:

- Types are fixed. Function parameters and return values need types (`int`, `float`, `string`, `bool`, `{T}`, your own `type`).
- No tables with keys, `nil`, closures, metatables, or multiple returns. Existing Lua programs will not run.
- Functions cannot see the top-level `local` variables; pass them as arguments.
- Arrays have a fixed size.
- Extras: `continue`, `+=` `-=` `*=` `/=`.

Built-ins: `print`, `input`, `tostring`, `int`, `float`, `array(n, value)`, `math.sqrt`, `math.floor`, `math.random`, `sub`, `contains`, `starts_with`, `read_file`, `write_file`, `clock_ms`, `serve`.

Run the tests with `python3 tests/run.py`. A game to try: `python3 rice run examples/guess.rice`.

## Not there yet

- Memory is only freed after each server request (no general free/GC)
- No modules, enums, or methods
- No borrow checker: arrays are shared by reference

## Benchmarks

Best time on one Linux cloud machine (gcc 13 `-O3` vs `rustc -C opt-level=3`, both with `target-cpu=native`). Sources are in `bench/`. The fib row is best of 5 runs, the sieve row best of 15.

| Test | Rice | Rust |
|---|---|---|
| recursive fib(38) | 0.061s | 0.115s |
| sieve of 50 million (odd numbers only) | 0.138s | 0.134s |

Results will differ on other machines. Two small tests do not mean Rice is always as fast as Rust.

## Claude Code

Open this folder with `claude`. It reads `CLAUDE.md` to learn Rice, and `/rice <what you want>` writes, checks, and runs a program. Claude Code is a separate product and needs its own access.

## Fun and chat

```
python3 rice joke
python3 rice coin
python3 rice dice 20
python3 rice 8ball will my code work
python3 rice rain
python3 rice chat yourname              # global room
python3 rice chat yourname --room abc   # another room
```

The chat is public: anyone who knows the room name can read and post, names are not verified, and there are no moderators. Messages go through the free service [ntfy.sh](https://ntfy.sh), which keeps them for about 12 hours by default, logs IP addresses, and limits how many you can send. Do not share personal information.

Auto mod censors common English and Indonesian swear words, hides links, emails and long numbers, and limits spam. `/mute <name>` hides someone for you. It runs inside each copy of Rice, so it can be dodged: someone can change the code or post to ntfy.sh directly, and it will miss some words.

## Credits

Made by Claude and name66666666666664.
