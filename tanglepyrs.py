import ast


class TangleError(Exception):
	pass


class TanglepyRs:
	def __init__(self, source: str):
		self.source = source

		self.macros = {}

	def register_macro(self, name: str, func: object) -> None:
		self.macros[name] = func

	def _macro(self, name: str, args: list) -> str:
		return self.macros[name](args)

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
		match expr.value:
			case ast.Call():
				return self.visit_call_expr(expr.value)
			case _:
				raise TangleError('Invalid expr: ' + str(type(expr)))
		return ''

	def visit_call_expr(self, call: ast.Call) -> str:
		# Ignore ctx, assume everything is a macro
		calling = call.func.id
		return self._macro(calling, call.args)
