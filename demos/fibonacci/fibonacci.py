from tanglepy_rs import TanglepyRs
from tanglepy_rs.std import import_std

import os


fib_file = '''
def fib(n: int) -> int:
	if n <= 1:
		return n
	return fib(n - 1) + fib(n - 2)

def get_common_max() -> int:
	max = 8
	increment = 1
	max = max + increment # Shadow max var

	return max
'''

source_main = '''
import fib

idx = 0
while idx < fib.get_common_max():
	print(fib.fib(idx))
	idx += 1
'''


try:
	os.mkdir('out')
except FileExistsError:
	pass


fib_tangle = TanglepyRs(fib_file)
import_std(fib_tangle)
with open('out/fib.rs', 'w') as file:
	file.write(fib_tangle.transpile())

main_tangle = TanglepyRs(source_main)
main_tangle.import_exports('fib', fib_tangle.scope)
import_std(main_tangle)
with open('out/main.rs', 'w') as file:
	file.write(main_tangle.transpile())

print('Created files in /out')
