from copy import deepcopy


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


	def clone(self) -> Scope:
		return deepcopy(self)
