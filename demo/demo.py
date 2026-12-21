from tanglepy_rs import TanglepyRs
from tanglepy_rs.std import import_std

import os


fib_file = '''
def fib(n: int) -> int:
	if n <= 1:
		return n
	return fib(n - 1) + fib(n - 2)

max = 8
increment = 1
max = max + increment # Shadow max var

idx = 0
while idx < max:
	print(fib(idx))
	idx += 1
'''

source_main = '''
import fib

fib.main()
'''


try:
	os.mkdir('out')
except FileExistsError:
	pass


main_tangle = TanglepyRs(source_main)
import_std(main_tangle)
with open('out/main.rs', 'w') as file:
	file.write(main_tangle.transpile())

fib_tangle = TanglepyRs(fib_file)
import_std(fib_tangle)
with open('out/fib.rs', 'w') as file:
	file.write(fib_tangle.transpile())

print('Created files in /out')
