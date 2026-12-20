import ast


class TanglepyRs:
	def __init__(self, source: str):
		self.source = source

	def transpile(self) -> str:
		print(ast.parse(self.source))
		return ''
