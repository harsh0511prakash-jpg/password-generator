"""Simple secure password generator with interactive prompts.

Usage: run `python3 harsh.py` and follow prompts.
"""
import secrets
import string
import random
import math


SIMILAR_CHARS = set('il1Lo0O')


def build_pool(include_lower, include_upper, include_digits, include_symbols, exclude_similar):
	pool = ''
	groups = []
	if include_lower:
		s = string.ascii_lowercase
		if exclude_similar:
			s = ''.join(ch for ch in s if ch not in SIMILAR_CHARS)
		pool += s
		groups.append(s)
	if include_upper:
		s = string.ascii_uppercase
		if exclude_similar:
			s = ''.join(ch for ch in s if ch not in SIMILAR_CHARS)
		pool += s
		groups.append(s)
	if include_digits:
		s = string.digits
		if exclude_similar:
			s = ''.join(ch for ch in s if ch not in SIMILAR_CHARS)
		pool += s
		groups.append(s)
	if include_symbols:
		s = '!@#$%^&*()-_=+[]{};:,.<>?'
		pool += s
		groups.append(s)
	return pool, groups


def generate_password(length=16, include_lower=True, include_upper=True,
					  include_digits=True, include_symbols=True,
					  exclude_similar=False):
	pool, groups = build_pool(include_lower, include_upper, include_digits, include_symbols, exclude_similar)
	if not pool:
		raise ValueError('No characters available to generate password. Select at least one character set.')
	if length < len(groups):
		raise ValueError(f'Length must be at least the number of required groups ({len(groups)}) to include one of each.')

	# Ensure at least one char from each selected group
	password_chars = [secrets.choice(group) for group in groups]
	remaining = length - len(password_chars)
	for _ in range(remaining):
		password_chars.append(secrets.choice(pool))

	# Shuffle securely
	random.SystemRandom().shuffle(password_chars)
	return ''.join(password_chars)


def estimate_strength(length, pool_size):
	if pool_size <= 0 or length <= 0:
		return {'bits': 0, 'times': {}}
	bits = length * math.log2(pool_size)
	# Time to try half the keyspace on average
	half_space = 2 ** (bits - 1)
	rates = {
		'online (1e3/s)': 1e3,
		'moderate attacker (1e6/s)': 1e6,
		'GPU (1e9/s)': 1e9,
		'large cluster (1e12/s)': 1e12,
	}
	times = {k: half_space / r for k, r in rates.items()}
	return {'bits': bits, 'times': times}


def format_duration(seconds):
	if seconds < 1:
		return f"{seconds:.3f} seconds"
	minute = 60
	hour = 60 * minute
	day = 24 * hour
	year = 365.25 * day
	if seconds < minute:
		return f"{int(seconds)} seconds"
	if seconds < hour:
		return f"{int(seconds // minute)} minutes"
	if seconds < day:
		return f"{int(seconds // hour)} hours"
	if seconds < year:
		return f"{int(seconds // day)} days"
	years = seconds / year
	if years < 1e6:
		return f"{years:.1f} years"
	return f"{years:.2e} years"


def ask_bool(prompt, default=True):
	y = 'Y' if default else 'y'
	n = 'n' if default else 'N'
	resp = input(f"{prompt} [{y}/{n}]: ").strip().lower()
	if resp == '':
		return default
	return resp[0] == 'y'


def ask_int(prompt, default, minimum=1, maximum=1024):
	while True:
		resp = input(f"{prompt} [{default}]: ").strip()
		if resp == '':
			return default
		try:
			v = int(resp)
			if v < minimum:
				print(f"Value must be >= {minimum}.")
				continue
			if v > maximum:
				print(f"Value must be <= {maximum}.")
				continue
			return v
		except ValueError:
			print('Please enter a valid integer.')


def interactive_main():
	print('Secure Password Generator')
	length = ask_int('Password length', 16, minimum=4, maximum=4096)
	print('Complexity levels: 1) low (lower+digits) 2) medium (lower+upper+digits) 3) high (lower+upper+digits+symbols)')
	comp = ask_int('Choose complexity level (1-3)', 3, minimum=1, maximum=3)
	exclude_similar = ask_bool('Exclude similar characters (i, l, 1, L, o, 0, O)?', False)
	count = ask_int('How many passwords to generate', 1, minimum=1, maximum=100)

	mapping = {
		1: (True, False, True, False),
		2: (True, True, True, False),
		3: (True, True, True, True),
	}
	include_lower, include_upper, include_digits, include_symbols = mapping.get(comp, mapping[3])

	try:
		pool, groups = build_pool(include_lower, include_upper, include_digits, include_symbols, exclude_similar)
		unique_pool_size = len(set(pool))
		for i in range(count):
			pwd = generate_password(length, include_lower, include_upper, include_digits, include_symbols, exclude_similar)
			strength = estimate_strength(len(pwd), unique_pool_size)
			print(pwd)
			print(f"  Entropy: {strength['bits']:.1f} bits")
			for k, sec in strength['times'].items():
				print(f"  Time to crack ({k}): {format_duration(sec)}")
			print()
	except ValueError as e:
		print('Error:', e)


if __name__ == '__main__':
	interactive_main()

