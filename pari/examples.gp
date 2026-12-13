/* PARI/GP number-theoretic examples for CarmichaelLab */

{
  n = 360;
  print("n = ", n);
  print("factor(n) = ", factor(n));
  print("eulerphi(n) = ", eulerphi(n));
  print("numdiv(n) = ", numdiv(n));
  print("isprime(2^61 - 1) = ", isprime(2^61 - 1));
  print("ispseudoprime(2^127 - 1) = ", ispseudoprime(2^127 - 1));
  print("Mod(3, 101)^100 = ", lift(Mod(3, 101)^100));
  print("Mod(7, 101)^(-1) = ", lift(Mod(7, 101)^(-1)));
}

{
  totient_bt(primes, idx, rem, cur, ~res) =
    if(rem == 1, listput(~res, cur); return);
    for(j = idx, #primes,
      my(p = primes[j]);
      if(p - 1 > rem, break);
      if(rem % (p - 1) == 0,
        my(r = rem \ (p - 1), v = cur * p);
        totient_bt(primes, j + 1, r, v, ~res);
        while(r % p == 0,
          r = r \ p;
          v = v * p;
          totient_bt(primes, j + 1, r, v, ~res);
        );
      );
    );
}

{
  totient_preimages(k) =
    my(res = List(), divs = divisors(k), primes = List());
    if(k == 1, return([1, 2]));
    if(k % 2 == 1, return([]));
    for(i = 1, #divs, if(isprime(divs[i] + 1), listput(~primes, divs[i] + 1)));
    totient_bt(primes, 1, k, 1, ~res);
    vecsort(Vec(res));
}

{
  forstep(k = 2, 16, 2,
    my(pre = totient_preimages(k));
    print("k=", k, " A(k)=", #pre, " preimages=", pre);
  );
}
quit
