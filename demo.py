from tanglepyrs import TanglepyRs
from std import import_std


source = '''
# Prints 'Hello, World!'
print("Hello,", "World!")

x = 5 + 5
y = 5 - 5
z = 5 * 5
w = 5 / 5
h = 5 % 5
'''


tangle = TanglepyRs(source)
import_std(tangle)
with open('out.rs', 'w') as file:
	file.write(tangle.transpile())
