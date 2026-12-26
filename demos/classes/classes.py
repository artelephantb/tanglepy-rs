from tanglepy_rs import TanglepyRs
from tanglepy_rs.std import import_std

import os


source = '''
class Vec3:
	x: float
	y: float
	z: float

class Person:
	name: str
	age: uint8

grandma: Person = Person('Grandma', 82)
grandpa: Person = Person('Grandpa', 82)

position: Vec3 = Vec3(10.2, 12.1, 8.5)

print(grandma.age)
print(grandpa.name)
print(position.x)
print(position.y)
print(position.z)
'''


try:
	os.mkdir('out')
except FileExistsError:
	pass


tangle = TanglepyRs(source)
import_std(tangle)
with open('out/classes.rs', 'w') as file:
	file.write(tangle.transpile())

print('Created files in /out')
