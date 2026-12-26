from tanglepy_rs import TanglepyRs
from tanglepy_rs.std import import_std

import os


source = '''
a = 2
match a:
	case 2:
		print('2')
	case _:
		print('No matches')
'''


try:
	os.mkdir('out')
except FileExistsError:
	pass


tangle = TanglepyRs(source)
import_std(tangle)
with open('out/main.rs', 'w') as file:
	file.write(tangle.transpile())

print('Created files in /out/main.rs')
