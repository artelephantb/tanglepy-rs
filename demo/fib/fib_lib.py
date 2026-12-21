def fib(n: int) -> int:
	if n <= 1:
		return n
	return fib(n - 1) + fib(n - 2)

def get_common_max() -> int:
	max = 8
	increment = 1
	max = max + increment # Shadow max var

	return max
