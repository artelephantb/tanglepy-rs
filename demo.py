from tanglepyrs import TanglepyRs
from std import import_std


source = '''
def check_num(n: int) -> None:
	if n == 0:
		print('n == 0')
	elif n == 10:
		print('n == 10')
	else:
		print('n != 0')

x = 2 + 3
y = x - 5

#check_num(y)
'''


tangle = TanglepyRs(source)
import_std(tangle)
with open('out.rs', 'w') as file:
	file.write(tangle.transpile())
