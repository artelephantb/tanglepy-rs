from tanglepyrs import TanglepyRs
from std import import_std


source = '''
def check_num(n: int) -> str:
	if n == 0:
		return 'n == 0'
	elif n == 10:
		return 'n == 10'
	else:
		return 'n != 0'

x = 2 + 3
y = x - 5

print(check_num(y))
'''


tangle = TanglepyRs(source)
import_std(tangle)
with open('out.rs', 'w') as file:
	file.write(tangle.transpile())
