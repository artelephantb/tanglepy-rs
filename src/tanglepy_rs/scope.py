from copy import deepcopy


class Scope:
	def __init__(self) -> None:
		self.vars = {}

	def init_var(self, name: str, type: str) -> None:
		'''Stores variable type'''
		self.vars[name] = type

	def get_var_type(self, name: str) -> str:
		'''Returns type of variable'''
		return self.vars[name]


	def clone(self) -> Scope:
		return deepcopy(self)
