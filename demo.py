from tanglepyrs import TanglepyRs
from std import import_std

from vfs import VFs


fib_file = '''
def fib(n: int) -> int:
	if n <= 1:
		return n
	return fib(n - 1) + fib(n - 2)

idx = 0
while idx < 8 + 1:
	print(fib(idx))
	idx += 1
'''

source_main = '''
import fib
'''


vfs = VFs(source_main)
vfs.create_file('fib.py', fib_file)


tangle = TanglepyRs(vfs)
import_std(tangle)
with open('out.rs', 'w') as file:
	file.write(tangle.transpile())
