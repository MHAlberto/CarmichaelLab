# SageMath examples for CarmichaelLab (for Linux / WSL 2 SageMath environments)
# Run with: sage sage/examples.sage

n = 360
print("n =", n)
print("factor(n) =", factor(n))
print("euler_phi(n) =", euler_phi(n))
print("divisors(n) =", divisors(n))
print("is_prime(2^61 - 1) =", is_prime(2**61 - 1))
print("power_mod(3, 100, 101) =", power_mod(3, 100, 101))
print("inverse_mod(7, 101) =", inverse_mod(7, 101))
