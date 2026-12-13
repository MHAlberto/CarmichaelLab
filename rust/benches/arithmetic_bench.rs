use criterion::{black_box, criterion_group, criterion_main, Criterion};
use carmichaellab_rs::arithmetic::{euler_totient_u64, factorize_u64};

fn bench_arithmetic(c: &mut Criterion) {
    c.bench_function("factorize_u64_1234567890123", |b| {
        b.iter(|| factorize_u64(black_box(1_234_567_890_123)))
    });
    c.bench_function("euler_totient_u64_1234567890123", |b| {
        b.iter(|| euler_totient_u64(black_box(1_234_567_890_123)))
    });
}

criterion_group!(benches, bench_arithmetic);
criterion_main!(benches);
