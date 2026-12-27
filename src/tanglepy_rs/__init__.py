import ast

from tanglepy_rs.scope import Scope
from tanglepy_rs import rsgen

from tanglepy_rs.error import TangleError, TangleNotImplemented


class TanglepyRs:
	def __init__(self, source: str, main_header='pub fn main(){'):
		self.source = source
		self.main_header = main_header

		self.imports = ''
		self.funcs = ''
		self.prefill = ''

		self.scope_stack = []
		self.scope = Scope()

		self.line: int

	def register_macro(self, name: str, func: object) -> None:
		self.scope.init_var(name, 'tpyrs.macro', func)

	def register_type_into(self, name: str, into: str) -> None:
		self.scope.init_var(name, 'tpyrs.type_into', into)

	def import_exports(self, import_name: str, exports: Scope) -> None:
		for var_key in exports.vars:
			type, value = exports.vars[var_key]
			self.scope.init_var(import_name + '::' + var_key, type, value)

	def transpile(self) -> str:
		tree = ast.parse(self.source)
 
		main = self.main_header
		for stmt in tree.body:
			main += self.execute(stmt)

		main += '}'

		return self.imports + self.funcs + self.prefill + main


	def open_scope(self) -> None:
		new_scope = self.scope.clone()
		self.scope_stack.append(self.scope)
		self.scope = new_scope

	def close_scope(self) -> None:
		self.scope = self.scope_stack.pop()


	def init_arguments(self, arguments: ast.arguments, class_properties=None) -> str:
		# Ignore posonlyargs, arg.type_comment, vararg, kwonlyargs, kw_defaults, kwarg, defaults]
		final_args = ''
		self_keyword = ''
		for idx, arg in enumerate(arguments):
			arg_name = arg.arg

			if class_properties and idx == 0:
				final_args += '&mut ' + arg_name
				self.scope.init_var(arg_name, 'tpyrs.class', class_properties)
				self_keyword = arg_name
			else:
				# Require annotation
				arg_type = self.evaluate(arg.annotation)
				final_args += arg_name + ':' + self.convert_type(arg_type)
				self.scope.init_var(arg_name, arg_type)

			if idx < len(arguments) - 1:
				final_args += ','

		return (final_args, self_keyword)


	def convert_type(self, type: str) -> str:
		'''Tries converting Python type to Rust type, raises error if none'''
		var_type = self.scope.get_var_type(type)
		match var_type:
			case 'tpyrs.class': return type
			case 'tpyrs.type_into': return self.scope.get_var_value(type)
			case _: raise TangleError(line, f'Not valid type: ' + type)

	def try_macro(self, name: str, args: list) -> str:
		'''Tries running a macro, or builds a function if not macro'''
		try:
			type = self.scope.get_var_type(name)
		except KeyError:
			raise TangleError(self.line, 'Function does not exist: ' + name)

		if type == 'tpyrs.macro':
			return self.scope.get_var_value(name)(self, args)
		elif type == 'tpyrs.function':
			arg_str = ''
			for idx, arg in enumerate(args):
				arg_str += self.evaluate(arg)
				if idx < len(args) - 1:
					arg_str += ','
			return name + '(' + arg_str + ')'
		elif type == 'tpyrs.class': # Class(...) -> Class::new(...)
			arg_str = ''
			for idx, arg in enumerate(args):
				arg_str += self.evaluate(arg)
				if idx < len(args) - 1:
					arg_str += ','
			return name + '::new(' + arg_str + ')'

		raise TangleError(self.line, 'Is not function or macro: ' + type)


	def get_type_str(self, thing: object) -> str:
		match thing:
			case bool():
				return 'bool'
			case int():
				return 'int'
			case float():
				return 'float'
			case str():
				return 'str'


	def visit_op(self, op: ast.operator) -> str:
		match op:
			case ast.Add():
				return '+='
			case ast.Sub():
				return '-='
			case ast.Mult():
				return '*='
			case ast.Div():
				return '/='
			case ast.Mod():
				return '%='

	def visit_cmpop(self, cmpop: ast.cmpop) -> str:
		match cmpop:
			case ast.Lt():
				return '<'
			case ast.Gt():
				return '>'
			case ast.LtE():
				return '<='
			case ast.GtE():
				return '>='
			case ast.Eq():
				return '=='
			case _:
				raise TangleNotImplemented(self.line, 'Comparative operator not implemented: ' + str(type(cmpop)))


	def init_class(self, target: str, annotation: str) -> None:
		for sub_var in self.scope.get_var_value(annotation):
			self.scope.init_var(target + '.' + sub_var[0], sub_var[1])

			if self.scope.get_var_type(sub_var[1]) == 'tpyrs.class':
				self.init_class(target + '.' + sub_var[0], sub_var[1])


	def execute(self, stmt: ast.stmt) -> str:
		self.line = stmt.lineno

		match stmt:
			case ast.Expr():
				return self.visit_expr_stmt(stmt)
			case ast.Assign():
				return self.visit_assign_stmt(stmt)
			case ast.AugAssign():
				return self.visit_aug_assign_stmt(stmt)
			case ast.AnnAssign():
				return self.visit_ann_assign_stmt(stmt)
			case ast.If():
				return self.visit_if_stmt(stmt)
			case ast.FunctionDef():
				return self.visit_function_def_stmt(stmt)
			case ast.ClassDef():
				return self.visit_class_def_stmt(stmt)
			case ast.Return():
				return self.visit_return_stmt(stmt)
			case ast.While():
				return self.visit_while_stmt(stmt)
			case ast.Import():
				return self.visit_import_stmt(stmt)
			case ast.With():
				return self.visit_with_stmt(stmt)
			case ast.Match():
				return self.visit_match_stmt(stmt)
			case _:
				raise TangleNotImplemented(self.line, 'Stmt not implemented: ' + str(type(stmt)))

	def execute_block(self, stmts: list) -> str:
		final = ''
		for stmt in stmts:
			final += self.execute(stmt)
		return final

	def evaluate(self, expr: ast.Expr) -> str:
		match expr:
			case ast.Constant():
				return self.visit_constant_expr(expr)
			case ast.Attribute():
				return self.visit_attribute_expr(expr)
			case ast.Name():
				return self.visit_name_expr(expr)
			case ast.BinOp():
				return self.visit_binary_expr(expr)
			case ast.Compare():
				return self.visit_compare_expr(expr)
			case ast.Call():
				return self.visit_call_expr(expr)
			case _:
				raise TangleNotImplemented(self.line, 'Expr not implemented: ' + str(type(expr)))

	def predict_expr_type(self, expr: ast.Expr) -> str:
		match expr:
			case ast.Constant():
				return self.visit_constant_expr_typing(expr)
			case ast.Attribute():
				return self.visit_attribute_expr_typing(expr)
			case ast.Name():
				return self.visit_name_expr_typing(expr)
			case ast.BinOp():
				return self.visit_binary_expr_typing(expr)
			case ast.Compare():
				return self.visit_compare_expr_typing(expr)
			case ast.Call():
				return self.visit_call_expr_typing(expr)
			case _:
				raise TangleNotImplemented(self.line, 'Expr typing not implemented: ' + str(type(expr)))


	def visit_expr_stmt(self, expr: ast.Expr) -> str:
		return rsgen.expr_stmt(self.evaluate(expr.value))

	def visit_assign_stmt(self, stmt: ast.Assign) -> str:
		# Assume one target (not x, y, z = (0, true, 'hi')), and ignore ctx
		target = self.evaluate(stmt.targets[0])
		value = self.evaluate(stmt.value)

		type = self.predict_expr_type(stmt.value)
		self.scope.init_var(target, type)

		return rsgen.dec_var(target, self.convert_type(type), value)

	def visit_aug_assign_stmt(self, stmt: ast.AugAssign) -> str:
		target = self.evaluate(stmt.target)
		op = self.visit_op(stmt.op)
		value = self.evaluate(stmt.value)

		type = self.predict_expr_type(stmt.value)
		target_type = self.scope.get_var_type(target)
		if target_type != type:
			raise TangleError(self.line, 'Unable to assign ' + str(type) + ' to ' + target_type)

		return rsgen.aug_var(target, op, value)

	def visit_ann_assign_stmt(self, stmt: ast.AnnAssign) -> str:
		target = self.evaluate(stmt.target)
		annotation = self.evaluate(stmt.annotation)
		value = None
		if stmt.value:
			value = self.evaluate(stmt.value)
		# Ignore simple

		self.scope.init_var(target, annotation)

		if self.scope.get_var_type(annotation) == 'tpyrs.class':
			self.init_class(target, annotation)

		return rsgen.dec_var(target, annotation, value)

	def visit_if_stmt(self, stmt: ast.If) -> str:
		test_type = self.predict_expr_type(stmt.test)

		test = self.evaluate(stmt.test)
		body = self.execute_block(stmt.body)

		orelse = ''
		if len(stmt.orelse) == 1 and type(stmt.orelse[0]) == ast.If:
			orelse = 'else ' + self.execute(stmt.orelse[0])
		elif len(stmt.orelse) != 0:
			orelse = 'else{' + self.execute_block(stmt.orelse) + '}'

		return rsgen.if_else(test, body, orelse=orelse)

	def visit_function_def_stmt(self, fn: ast.FunctionDef) -> str:
		name = fn.name
		returns = self.convert_type(self.evaluate(fn.returns)) # Require return
		self.scope.init_var(name, 'tpyrs.function', value=returns)

		self.open_scope()
		final_args = self.init_arguments(fn.args.args)[0]
		
		body = self.execute_block(fn.body)

		# Ignore decorator_list
		# Ignore type_comment
		# Ignore type_params

		# Add outside main function
		self.funcs += rsgen.dec_fn(name, final_args, returns, body)

		self.close_scope()
		return ''

	def visit_class_def_stmt(self, stmt: ast.ClassDef) -> str: # TODO: Clean-up this function
		name = stmt.name

		# Ignore bases
		# Ignore keywords
		items_typed = ''
		items = ''
		items_list = []

		init_method_prefill = ''
		methods = ''

		self.open_scope()
		for body_stmt in stmt.body:
			match body_stmt:
				case ast.Assign():
					target = self.evaluate(body_stmt.targets[0])
					value = self.evaluate(body_stmt.value) # Ignore value for now
					type = self.predict_expr_type(body_stmt.value)

					self.scope.init_var(target, type)

					items_typed += target + ':' + self.convert_type(type) + ','
					items += target + ','
					items_list.append((target, type, value))

					# Redefine in __init__
					init_method_prefill += rsgen.dec_var(target, self.convert_type(type), value)

				case ast.AnnAssign():
					target = self.evaluate(body_stmt.target)
					annotation = self.evaluate(body_stmt.annotation)

					self.scope.init_var(target, annotation)

					items_typed += target + ':' + self.convert_type(annotation) + ','
					items += target + ','
					items_list.append((target, annotation, None))

					# Redefine in __init__
					init_method_prefill += rsgen.dec_var(target, self.convert_type(type), value)

				case ast.FunctionDef():
					function_name = body_stmt.name
					returns = self.convert_type(self.evaluate(body_stmt.returns)) # Require return

					self.open_scope()
					final_args, self_keyword = self.init_arguments(body_stmt.args.args, class_properties=items_list)

					body = ''
					for function_stmt in body_stmt.body:
						match function_stmt:
							case ast.Assign():
								if isinstance(function_stmt.targets[0], ast.Attribute) and function_stmt.targets[0].value.id == self_keyword: # Assume Name
									target = function_stmt.targets[0].attr
									value = self.evaluate(function_stmt.value)
									type = self.predict_expr_type(function_stmt.value)
									self.scope.init_var(target, type, value)
									items_typed += target + ':' + self.convert_type(type) + ','
									items += target + ','
									items_list.append((target, type, None))

									body += rsgen.update_var('self.' + target, value + '.clone()')
									self.scope.init_var('self.' + target, type, value)
								else:
									body += self.execute(function_stmt)
							case _:
								body += self.execute(function_stmt)

					# Ignore decorator_list
					# Ignore type_comment
					# Ignore type_params

					if function_name == '__init__':
						methods += rsgen.dec_fn('new', final_args, 'Self', init_method_prefill + body + 'Self{' + items + '}')
					else:
						methods += rsgen.dec_fn(function_name, final_args, returns, body)
					self.close_scope()
				case _:
					# Every other stmt should be moved into the __init__ function
					init_method_prefill += self.execute(body_stmt)
		self.close_scope()

		# Ignore decorator_list
		# Ignore type_params

		self.scope.init_var(name, 'tpyrs.class', items_list)

		self.funcs += rsgen.struct(name, items_typed)
		self.funcs += rsgen.impl(name, methods)

		return ''

	def visit_return_stmt(self, ret: ast.Return) -> str:
		return rsgen.ret(self.evaluate(ret.value))

	def visit_while_stmt(self, stmt: ast.While) -> str:
		test = self.evaluate(stmt.test)
		body = self.execute_block(stmt.body)
		# Ignore orelse

		if test == 'true': return rsgen.forever(body)

		return rsgen.while_loop(test, body)

	def visit_import_stmt(self, stmt: ast.Import) -> str:
		for alias in stmt.names: # Assume it to be an alias, ignore asname
			self.imports += 'mod ' + alias.name.replace('.', '::') + ';' # Assume it to be local
			self.scope.init_var(alias.name.split('::')[-1], 'tpyrs.import')

		return ''

	def visit_with_stmt(self, stmt: ast.With) -> str:
		withitem = stmt.items[0] # Assume only one withitem

		optional_vars = self.evaluate(withitem.optional_vars)
		body = self.execute_block(stmt.body)
		# Ignore type_comment

		calling = self.evaluate(withitem.context_expr.func)
		try:
			return self.macros[calling](self, body, withitem.context_expr.args)
		except KeyError:
			raise TangleError(self.line, 'Unable to use with keyword using function: ' + calling)

	def visit_match_stmt(self, stmt: ast.Match) -> str:
		subject = self.evaluate(stmt.subject)
		subject_get_type_str = False
		cases = ''
		for case in stmt.cases:
			match case.pattern:
				case ast.MatchValue():
					cases += rsgen.match_case(
						self.evaluate(case.pattern.value),
						self.execute_block(case.body)
					)
					# Ignore guard
				case ast.MatchAs(): # Assume to be 'case _'
					cases += rsgen.match_case('_', self.execute_block(case.body))
				case ast.MatchClass(): # Ignore patterns, kwd_attrs, kwd_patterns, guard
					cases += rsgen.match_case(
						'"' + self.convert_type(self.evaluate(case.pattern.cls)) + '"',
						self.execute_block(case.body)
					)
					subject_get_type_str = True
				case _:
					raise TangleNotImplemented(self.line, 'Match case pattern not implemented: ' + str(type(case.pattern)))

		return rsgen.match_dec(subject, cases, subject_get_type_str=subject_get_type_str)


	def visit_constant_expr(self, constant: ast.Constant) -> str:
		# Ignore kind
		match constant.value:
			case bool():
				return 'true' if constant.value else 'false'
			case int():
				return str(constant.value)
			case float():
				return str(constant.value)
			case str():
				return '"' + constant.value + '".to_string()'
			case None:
				return 'None'
			case _:
				raise TangleNotImplemented(self.line, 'Constant type not implemented: ' + str(type(constant.value)))

	def visit_attribute_expr(self, expr: ast.Attribute) -> str:
		use_period = True

		on = self.evaluate(expr.value)
		on_type = self.scope.get_var_type(on)
		if on_type == 'tpyrs.class' or on_type == 'tpyrs.import':
			use_period = False

		attr = expr.attr

		if use_period:
			try:
				self.scope.get_var_value(on + '.' + attr)
			except KeyError:
				raise TangleError(self.line, f'Invalid attribute \'{attr}\' on \'{on}\'')

		if use_period:
			return on + '.' + attr
		else:
			return on + '::' + attr

	def visit_name_expr(self, name: ast.Name) -> str:
		if type(name.ctx) == ast.Load:
			try:
				self.scope.get_var_value(name.id)
			except KeyError:
				raise TangleError(self.line, 'Variable does not exist: ' + name.id)
		# Ignore ctx
		return name.id

	def visit_binary_expr(self, binary: ast.BinOp) -> str:
		binary_type = self.predict_expr_type(binary)

		left = self.evaluate(binary.left)
		right = self.evaluate(binary.right)

		match binary.op:
			case ast.Add():
				return left + '+' + right
			case ast.Sub():
				return left + '-' + right
			case ast.Mult():
				return left + '*' + right
			case ast.Div():
				return left + '/' + right
			case ast.Mod():
				return left + '%' + right
			case _:
				raise TangleNotImplemented(self.line, 'Binary opperation not implemented: ' + str(type(binary.op)))

	def visit_compare_expr(self, compare: ast.Compare) -> str:
		left = self.evaluate(compare.left)
		op = self.visit_cmpop(compare.ops[0]) # Only use index 0
		to = self.evaluate(compare.comparators[0]) # Only use index 0
		return left + op + to

	def visit_call_expr(self, call: ast.Call) -> str:
		calling = self.evaluate(call.func)
		return self.try_macro(calling, call.args)


	def visit_constant_expr_typing(self, constant: ast.Constant) -> str:
		return self.get_type_str(constant.value)

	def visit_attribute_expr_typing(self, expr: ast.Attribute) -> str:
		return self.predict_expr_type(expr.value)

	def visit_name_expr_typing(self, name: ast.Name) -> str:
		return self.scope.get_var_type(name.id)

	def visit_binary_expr_typing(self, binary: ast.BinOp) -> str:
		left = self.predict_expr_type(binary.left)
		right = self.predict_expr_type(binary.right)

		if left != right:
			raise TangleError(self.line, 'Can\'t combine types: ' + str(left) + ' to ' + str(right))

		return left

	def visit_compare_expr_typing(self, compare: ast.Compare) -> str:
		left = self.predict_expr_type(compare.left)
		to = self.predict_expr_type(compare.comparators[0]) # Only use index 0

		if left != to:
			raise TangleError(self.line, 'Can\'t combine types: ' + str(left) + ' to ' + str(right))

		return left

	def visit_call_expr_typing(self, call: ast.Call) -> str:
		return 'callable'


if __name__ == '__main__':
	import sys
	from tanglepy_rs.cli import main

	sys.exit(main())
