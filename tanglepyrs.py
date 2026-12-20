import ast


class TanglepyRs:
	def __init__(self, source: str):
		self.source = source

	def transpile(self) -> str:
		tree = ast.parse(self.source)
		final = ''
		for stmt in tree.body:
			# Assume stmt is always is a print statement
			final += 'fn main(){println!('
			args = stmt.value.args
			for arg in args:
				final += '"' + arg.value + '"'
			final += ');}'
		return final
