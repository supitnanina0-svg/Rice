// Sieve of Eratosthenes, odd numbers only.
// composite[k] stands for the number 2k + 1.
fn main() {
    let n: usize = 50_000_000;
    let half = n / 2;
    let mut composite = vec![false; half];
    let mut count = 1; // the prime 2
    for k in 1..half {
        let i = 2 * k + 1;
        if !composite[k] {
            count += 1;
            if i * i < n {
                for j in (i * i / 2..half).step_by(i) {
                    composite[j] = true;
                }
            }
        }
    }
    println!("primes: {}", count);
}
