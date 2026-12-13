# AGENTS.md — PomeranceML Experimental Protocol

1. **Epistemic Discipline:** Never call an ML-observed pattern a theorem. Classify every finding strictly as: *Known identity*, *Experimental observation*, *Open hypothesis*, *Refuted hypothesis*, *Proven lemma*, or *Formally verified result*.
2. **Anti-Leakage:** Never include target-derived columns (`candidate_prime_count`, `failure_density`, `external_failure_count`, `internal_failure_count`, `first_failure_prime`, `last_failure_prime`) as inputs when predicting `failure_count`.
3. **No Naive Classification:** Never train a binary classifier on `satisfies_pomerance` (zero positive examples exist).
4. **Magnitude-Interval Validation:** Always evaluate generalization on strictly larger magnitude intervals and out-of-distribution support families (`Dataset C`).
5. **Exact Completeness:** Never conflate partial/overflowed divisor enumerations with complete obstruction sets (`computation_complete == 1` only).
