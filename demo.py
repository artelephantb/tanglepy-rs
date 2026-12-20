from tanglepyrs import TanglepyRs
from std import import_std


source = '''
x = 2 + 3
y = x - 5
if y == 0:
	print('y == 0')
elif y == 10:
	print('y == 10')
else:
	print('y != 0')
'''


tangle = TanglepyRs(source)
import_std(tangle)
with open('out.rs', 'w') as file:
	file.write(tangle.transpile())
