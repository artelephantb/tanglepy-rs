from tanglepyrs import TanglepyRs
from std import import_std


tangle = TanglepyRs('print("Hello, World!")')
import_std(tangle)
with open('out.rs', 'w') as file:
	file.write(tangle.transpile())
