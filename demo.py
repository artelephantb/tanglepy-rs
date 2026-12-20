from tanglepyrs import TanglepyRs
from std import import_std


source = '''
def fib(n: int) -> int:
	if n <= 1:
		return n
	return fib(n - 1) + fib(n - 2)

idx = 0
while idx < 8 + 1:
	print(fib(idx))
	idx += 1
'''


tangle = TanglepyRs(source)
import_std(tangle)
with open('out.rs', 'w') as file:
	file.write(tangle.transpile())
