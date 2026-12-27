# Rich

Bahasa pemrograman kecil: sintaks mirip Rust, lebih simpel, di-compile ke C lalu ke native.

## Pakai

Butuh Python 3 dan gcc atau clang.

```
./rich run examples/hello.rich      # compile + jalankan
./rich build examples/hello.rich    # bikin binary
./rich emit examples/hello.rich     # lihat kode C hasilnya
```

## Bahasa (v0.1)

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
    let a = [0; 5]          // array: nilai awal; jumlah
    a[0] = len(a)
    print(p.name, p.score, a[0])
}
```

- Tipe: `int` (64-bit), `float`, `bool`, `str`, `[T]`, struct
- Tipe variabel ditebak otomatis; semua `let` bisa diubah
- `if` / `else`, `while`, `for i in a..b`, `break`, `continue`
- Bawaan: `print`, `len`, `int`, `float`, `sqrt`
- Cek index array dan pembagian nol saat runtime
- Titik koma opsional

## Belum ada

- Memori array belum dibebaskan (belum ada free/GC)
- Belum ada penggabungan string, modul, enum, atau method
- Tidak ada borrow checker: array dibagi lewat referensi

## Benchmark

Waktu terbaik dari 5 run, di satu mesin Linux cloud (gcc 13 `-O3` vs `rustc -C opt-level=3`, keduanya `target-cpu=native`). Sumber ada di `bench/`.

| Tes | Rich | Rust |
|---|---|---|
| fib(38) rekursif | 0.072s | 0.133s |
| sieve 50 juta | 0.309s | 0.289s |

Hasil di mesin lain bisa beda. Dua tes kecil ini tidak berarti Rich selalu secepat Rust.
