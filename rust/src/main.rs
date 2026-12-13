use std::collections::BTreeMap;
use std::env;
use std::io::{self, Read};
use std::str::FromStr;

use num_bigint::BigUint;
use serde::{Deserialize, Serialize};

use carmichaellab_rs::arithmetic::{
    batch_totient_u64, divisors_u64, euler_totient_u64, factorize_u64,
};
use carmichaellab_rs::factorized::FactoredInt;
use carmichaellab_rs::primality::classify_primality_big;

#[derive(Deserialize)]
struct SingleU64 {
    n: u64,
}

#[derive(Deserialize)]
struct BigStr {
    n: String,
}

#[derive(Deserialize)]
struct BatchReq {
    values: Vec<u64>,
}

#[derive(Deserialize)]
struct FactoredReq {
    factors: BTreeMap<u64, u64>,
}

#[derive(Serialize)]
struct TotientResp {
    n: u64,
    totient: u64,
}

#[derive(Serialize)]
struct FactorResp {
    n: u64,
    factors: Vec<(u64, u32)>,
}

#[derive(Serialize)]
struct DivisorsResp {
    n: u64,
    divisors: Vec<u64>,
}

fn main() {
    let args: Vec<String> = env::args().collect();
    if args.len() < 2 {
        eprintln!("Usage: carmichaellab-cli <totient|factorize|divisors|primality|factored-totient|batch-totient>");
        std::process::exit(2);
    }
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).expect("read stdin");

    match args[1].as_str() {
        "totient" => {
            let req: SingleU64 = serde_json::from_str(&input).expect("valid JSON {n}");
            let out = TotientResp {
                n: req.n,
                totient: euler_totient_u64(req.n),
            };
            println!("{}", serde_json::to_string(&out).unwrap());
        }
        "factorize" => {
            let req: SingleU64 = serde_json::from_str(&input).expect("valid JSON {n}");
            let out = FactorResp {
                n: req.n,
                factors: factorize_u64(req.n),
            };
            println!("{}", serde_json::to_string(&out).unwrap());
        }
        "divisors" => {
            let req: SingleU64 = serde_json::from_str(&input).expect("valid JSON {n}");
            let out = DivisorsResp {
                n: req.n,
                divisors: divisors_u64(req.n),
            };
            println!("{}", serde_json::to_string(&out).unwrap());
        }
        "primality" => {
            let req: BigStr = serde_json::from_str(&input).expect("valid JSON {n: string}");
            let n = BigUint::from_str(&req.n).expect("valid unsigned decimal integer");
            let res = classify_primality_big(&n);
            println!("{}", serde_json::to_string(&res).unwrap());
        }
        "factored-totient" => {
            let req: FactoredReq = serde_json::from_str(&input).expect("valid JSON {factors}");
            let f = FactoredInt::from_map(req.factors);
            let phi = f.totient_factored();
            println!("{}", serde_json::to_string(&phi).unwrap());
        }
        "batch-totient" => {
            let req: BatchReq = serde_json::from_str(&input).expect("valid JSON {values}");
            let out = batch_totient_u64(&req.values);
            println!("{}", serde_json::to_string(&out).unwrap());
        }
        cmd => {
            eprintln!("Unknown command: {cmd}");
            std::process::exit(2);
        }
    }
}
