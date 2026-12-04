# test

Test repository for Kimchi agent workflows.

## Contents

- `fibonacci.py` — enumerates Fibonacci numbers and reports sequence statistics.

## Usage

```sh
python3 fibonacci.py 10
python3 fibonacci.py 10 --skip 2 --summary
```

Use `--skip N` to omit the first N generated values. Add `--summary` to print
the count, sum, and average of the displayed values after the sequence.
