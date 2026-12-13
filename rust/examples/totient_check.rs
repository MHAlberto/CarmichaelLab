use carmichaellab_rs::factorized::FactoredInt;

fn main() {
    let n = FactoredInt::from_u64(12);
    let m = FactoredInt::from_u64(10);
    println!(
        "phi(12) == phi(10)? {} (phi(12)={:?})",
        n.same_totient(&m),
        n.totient_factored().factors
    );
}
