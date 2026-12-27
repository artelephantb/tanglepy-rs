from tanglepy_rs import TanglepyRs
from tanglepy_rs.std import import_std

import os


source = '''
class Name:
	first: str
	last: str

class Person:
	name: Name
	age: uint8

#helen: Person = Person(Name('Helen', 'Reitsma'), 32)
#billy: Person = Person(Name('Billy', 'Quiver'), 5)
#susan: Person = Person(Name('Susan', 'Kurtz'), 12)
#mark: Person = Person(Name('Mark', 'Cornelius'), 84)

#print(helen.name.first)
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
