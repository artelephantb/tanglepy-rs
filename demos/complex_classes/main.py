from tanglepy_rs import TanglepyRs
from tanglepy_rs.std import import_std

import os


source = '''
class Name:
	t = 5
	while t > 1:
		t -= 1
	p: int = 2
	p += 1

	#def __init__(self, first: str, last: str) -> None:
	#	self.first: str = first
	#	self.last: str = last

	#def get_first_name(self) -> str:
	#	return self.first

	#def get_last_name(self) -> str:
	#	return self.last

class Person:
	def __init__(self, name: Name, age: uint8) -> None:
		name: Name
		age: uint8

#helen: Person = Person(Name('Helen', 'Reitsma'), 32)
#billy: Person = Person(Name('Billy', 'Quiver'), 5)
#susan: Person = Person(Name('Susan', 'Kurtz'), 12)
#mark: Person = Person(Name('Mark', 'Cornelius'), 84)

#print(helen.name.get_first_name())
#print(helen.name.first)
print(Name().t)
'''


try:
	os.mkdir('out')
except FileExistsError:
	pass


tangle = TanglepyRs(source)
import_std(tangle)
with open('out/main.rs', 'w') as file:
	file.write(tangle.transpile())

print('Exported as /out/main.rs')
