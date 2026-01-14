# Secure Password Generator (`harsh.py`)

This small Python utility generates cryptographically secure passwords and estimates their strength.

Contents
- `harsh.py` — interactive password generator and helpers.

Quick start

```bash
cd "/Users/harshprakash/my projects/hello world"
python3 harsh.py
```

You will be prompted for a password length, a complexity level (low/medium/high), whether to exclude visually similar characters, and how many passwords to generate.

What the code does (file: `harsh.py`)

- `build_pool(include_lower, include_upper, include_digits, include_symbols, exclude_similar)`
  - Builds the character pool and groups for each selected character set.
  - If `exclude_similar` is True, characters like `i`, `l`, `1`, `L`, `o`, `0`, `O` are removed from letter/digit sets.

- `generate_password(length, include_lower, include_upper, include_digits, include_symbols, exclude_similar)`
  - Uses the `secrets` module to choose characters securely.
  - Ensures at least one character from each selected group appears in the password.
  - Shuffles using `random.SystemRandom()` and returns the password string.

- `estimate_strength(length, pool_size)`
  - Estimates entropy in bits as `length * log2(pool_size)`.
  - Calculates expected time-to-crack (average: half the keyspace) for a few attacker rates:
    - online (1e3 guesses/sec), moderate (1e6/s), GPU (1e9/s), large cluster (1e12/s).

- `format_duration(seconds)`
  - Formats seconds into a human-friendly unit (seconds/minutes/hours/days/years).

- Interactive helpers: `ask_bool`, `ask_int`, and `interactive_main` (the CLI prompt flow).

Complexity levels
- 1 — low: lowercase + digits
- 2 — medium: lowercase + uppercase + digits
- 3 — high: lowercase + uppercase + digits + symbols

Interpreting the strength output
- Entropy (bits): higher is better. 80+ bits is typically strong for most practical uses; 128+ bits is extremely strong.
- Time-to-crack: a rough estimate assuming an attacker must brute-force the keyspace. These are illustrative, not a formal security audit.

Notes & recommendations
- The generator is intended for creating random passwords for user accounts and similar uses. Do not store generated passwords in plain text.
- If you want a non-interactive/flag-based interface, the script can be extended with `argparse` to accept `--length`, `--count`, and `--complexity` options.
- Optionally add `pyperclip` to copy generated passwords to clipboard.

Example output

```
Secure Password Generator
Password length [16]: 16
Choose complexity level (1-3) [3]: 3
Exclude similar characters (i, l, 1, L, o, 0, O)? [y/n]: n
How many passwords to generate [1]: 1

pP;9Imd*r{i-
  Entropy: 77.3 bits
  Time to crack (online (1e3/s)): 9.4e+19 years
  Time to crack (moderate attacker (1e6/s)): 9.4e+16 years
  Time to crack (GPU (1e9/s)): 94015841100748.8 years
  Time to crack (large cluster (1e12/s)): 94015841100.7 years
```

License

Use and adapt freely.
