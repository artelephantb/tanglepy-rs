from tanglepyrs import TanglepyRs
from std import import_std


source = '''
# Prints 'Hello, World!'
print("Hello,", "World!")

x = 2 + 3
y = x - 5
'''


tangle = TanglepyRs(source)
import_std(tangle)
with open('out.rs', 'w') as file:
	file.write(tangle.transpile())
