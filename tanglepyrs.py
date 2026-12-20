import ast


class TangleError(Exception):
	pass


class TanglepyRs:
	def __init__(self, source: str):
		self.source = source

	def transpile(self) -> str:
		tree = ast.parse(self.source)

		final = ''
		for stmt in tree.body:
			final += self.visit_stmt(stmt)

		return final


	def visit_stmt(self, stmt: ast.stmt) -> str:
		match stmt:
			case ast.Expr():
				return self.visit_expr_stmt(stmt)
			case _:
				raise TangleError('Invalid stmt: ' + str(type(stmt)))


	def visit_expr_stmt(self, expr: ast.Expr) -> str:
		print(expr)
		return ''
