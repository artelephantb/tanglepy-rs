from tanglepyrs import TanglepyRs


tangle = TanglepyRs('print("Hello, World!")')
with open('out.rs', 'w') as file:
	file.write(tangle.transpile())
