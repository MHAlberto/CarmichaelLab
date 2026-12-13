use std::env;
use std::path::PathBuf;

use pomeranceml_gen::dataset::{generate_dataset_a, generate_dataset_b, generate_dataset_c};

fn main() {
    let args: Vec<String> = env::args().collect();
    if args.len() < 4 {
        eprintln!("Usage:");
        eprintln!("  pomeranceml-gen A <limit> <out_csv> <ckpt_json> [chunk_size] [max_divisors]");
        eprintln!("  pomeranceml-gen B <a_limit> <out_csv> <ckpt_json> [chunk_size] [max_divisors]");
        eprintln!("  pomeranceml-gen C <count> <out_csv> <ckpt_json> [seed] [max_divisors]");
        std::process::exit(2);
    }

    let mode = args[1].as_str();
    let limit: u64 = args[2].parse().expect("valid limit/count");
    let out_csv = PathBuf::from(&args[3]);
    let ckpt_path = PathBuf::from(args.get(4).expect("ckpt_json path"));

    match mode {
        "A" => {
            let chunk: u64 = args.get(5).and_then(|s| s.parse().ok()).unwrap_or(100_000);
            let max_div: u128 = args.get(6).and_then(|s| s.parse().ok()).unwrap_or(2_000_000);
            let res = generate_dataset_a(limit, chunk, max_div, &out_csv, &ckpt_path).expect("dataset A");
            println!("{}", serde_json::to_string_pretty(&res).unwrap());
        }
        "B" => {
            let chunk: u64 = args.get(5).and_then(|s| s.parse().ok()).unwrap_or(100_000);
            let max_div: u128 = args.get(6).and_then(|s| s.parse().ok()).unwrap_or(2_000_000);
            let res = generate_dataset_b(limit, chunk, max_div, &out_csv, &ckpt_path).expect("dataset B");
            println!("{}", serde_json::to_string_pretty(&res).unwrap());
        }
        "C" => {
            let seed: u64 = args.get(5).and_then(|s| s.parse().ok()).unwrap_or(20261213);
            let max_div: u128 = args.get(6).and_then(|s| s.parse().ok()).unwrap_or(500_000);
            let res = generate_dataset_c(limit as usize, max_div, seed, &out_csv, &ckpt_path).expect("dataset C");
            println!("{}", serde_json::to_string_pretty(&res).unwrap());
        }
        other => {
            eprintln!("Unknown mode: {other}");
            std::process::exit(2);
        }
    }
}
