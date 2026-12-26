from copy import deepcopy
from tanglepy_rs.error import TangleError


class Scope:
	def __init__(self) -> None:
		self.vars = {}

	def init_var(self, name: str, type: str, value=None) -> None:
		'''Stores variable type'''
		self.vars[name] = (type, value)

	def get_var_type(self, name: str) -> str:
		'''Returns type of variable'''
		return self.vars[name][0]

	def get_var_value(self, name: str) -> str:
		'''Returns value of variable'''
		return self.vars[name][1]

	def get_var_expect_type(self, line: int, name: str, type: str) -> str:
		'''Returns value of variable, raises error if not same type'''
		var = self.vars[name]
		if var[0] == type:
			return var[1]
		else:
			raise TangleError(line, f'Type of {var[0]} is not {type}')


	def clone(self) -> Scope:
		return deepcopy(self)
