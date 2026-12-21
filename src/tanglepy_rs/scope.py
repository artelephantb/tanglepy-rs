class Scope:
	def __init__(self) -> None:
		self.vars = {}

	def init_var(self, name: str, type: str) -> None:
		'''Stores var type'''
		self.vars[name] = type

	def get_var_type(self, name: str) -> str:
		'''Returns type of var'''
		return self.vars[name]
