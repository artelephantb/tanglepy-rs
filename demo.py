from tanglepyrs import TanglepyRs
from std import import_std


source = '''
print('Hello')
x = 2 + 3
y = x - 5
print(y)
'''


tangle = TanglepyRs(source)
import_std(tangle)
with open('out.rs', 'w') as file:
	file.write(tangle.transpile())
