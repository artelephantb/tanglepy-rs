import ast


class TangleError(Exception):
	pass


class TanglepyRs:
	def __init__(self, source: str, main_header='fn main(){'):
		self.source = source
		self.main_header = main_header

		self.macros = {}

	def register_macro(self, name: str, func: object) -> None:
		self.macros[name] = func

	def _macro(self, name: str, args: list) -> str:
		return self.macros[name](self, args)

	def transpile(self) -> str:
		tree = ast.parse(self.source)

		imports = ''
		main = self.main_header
		for stmt in tree.body:
			main += self.execute(stmt) + ';'

		main += '}'

		return imports + main


	def execute(self, stmt: ast.stmt) -> str:
		match stmt:
			case ast.Expr():
				return self.visit_expr_stmt(stmt)
			case ast.Assign():
				return self.visit_assign_stmt(stmt)
			case _:
				raise TangleError('Invalid stmt: ' + str(type(stmt)))

	def evaluate(self, expr: ast.Expr) -> str:
		match expr:
			case ast.Constant():
				return self.visit_constant_expr(expr)
			case ast.Name():
				return self.visit_name_expr(expr)
			case ast.BinOp():
				return self.visit_binary_expr(expr)
			case ast.Call():
				return self.visit_call_expr(expr)
			case _:
				raise TangleError('Invalid expr: ' + str(type(expr)))


	def visit_expr_stmt(self, expr: ast.Expr) -> str:
		return self.evaluate(expr.value)

	def visit_assign_stmt(self, assign: ast.Assign) -> str:
		# Assume one target (not x, y, z = (0, true, 'hi')), and ignore ctx
		target = assign.targets[0].id
		value = self.evaluate(assign.value)

		return 'let ' + target + '=' + value


	def visit_constant_expr(self, constant: ast.Constant) -> str:
		# Ignore kind
		value: str
		match constant.value:
			case int():
				value = constant.value
			case str():
				value = '"' + constant.value + '"'
			case _:
				raise TangleError('Constant type not implemented: ' + str(type(constant.value)))

		return value

	def visit_name_expr(self, name: ast.Name) -> str:
		# Ignore ctx
		return name.id

	def visit_binary_expr(self, binary: ast.BinOp) -> str:
		left = self.evaluate(binary.left)
		right = self.evaluate(binary.right)

		match binary.op:
			case ast.Add():
				return str(left) + '+' + str(right)
			case ast.Sub():
				return str(left) + '-' + str(right)
			case ast.Mult():
				return str(left) + '*' + str(right)
			case ast.Div():
				return str(left) + '/' + str(right)
			case ast.Mod():
				return str(left) + '%' + str(right)
			case _:
				raise TangleError('Invalid binary opperation: ' + str(type(binary.op)))

	def visit_call_expr(self, call: ast.Call) -> str:
		# Assume everything is a macro
		calling = self.evaluate(call.func)
		return self._macro(calling, call.args)
