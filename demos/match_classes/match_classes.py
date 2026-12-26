from tanglepy_rs import TanglepyRs
from tanglepy_rs.std import import_std, import_get_type

import os


source = '''
a = 2
match a:
	case str():
		print('String!')
	case int():
		print('Integer!')
	case _:
		print('No matches')
'''


try:
	os.mkdir('out')
except FileExistsError:
	pass


tangle = TanglepyRs(source)
import_std(tangle)
import_get_type(tangle) # Required to use experimental class matching

with open('out/main.rs', 'w') as file:
	file.write(tangle.transpile())

print('Created files in /out/main.rs')
