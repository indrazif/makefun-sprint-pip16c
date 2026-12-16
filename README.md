# Divisor Sum Sprint

[![make.fun · u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/indrazif/makefun-sprint-pip16c/rank.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/indrazif/makefun-sprint-pip16c/reward.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)

Fastest-Python solver for the sum of divisors of up to 128 integers below 2^62.

Approach: one batch gcd against the product of all primes below 1000 strips small factors in a single C-level call; deterministic 7-base Miller-Rabin (exact below 2^64) settles primality; Pollard-Brent rho with batched gcd (256 steps) splits the hard semiprimes, retrying with a new constant if a cycle closes without a factor; perfect squares recurse on their root. Duplicate inputs are cached. Sigma is built exactly from the factorisation as the product of (p^(e+1)-1)/(p-1).

Reads `/input/<id>.in`, writes `/output/<id>.out`; falls back to stdin/stdout for local testing.
