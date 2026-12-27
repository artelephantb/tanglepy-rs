'''Helper functions for generating Rust code'''


def expr_stmt(expr: str) -> str:
	return expr + ';'

def dec_var(target: str, type: str, value=None) -> str:
	if value:
		return 'let mut ' + target + ':' + type + '=' + value + ';'
	return 'let mut ' + target + ':' + type + ';'

def update_var(target: str, value: str) -> str:
	return target + '=' + value + ';'

def aug_var(target: str, op: str, value: str) -> str:
	return target + op + value + ';'

def if_else(test: str, body: str, orelse='') -> str:
	return 'if ' + test + '{' + body + '}' + orelse

def dec_fn(
	name: str,
	params: str,
	returns: str,
	body = None,
	is_public = True
) -> str:
	body_final = ''
	if body != None:
		body_final = '{' + body + '}'
	return ('pub ' if is_public else '') + 'fn ' + name + '(' + params + ')->' + returns + body_final

def ret(value: str) -> str:
	return 'return ' + value

def forever(body: str) -> str:
	return 'loop{' + body + '}'

def while_loop(test: str, body: str) -> str:
	return 'while ' + test + '{' + body + '}'

def struct(name: str, items: str) -> str:
	return 'struct ' + name + '{' + items + '}'

def impl(name: str, body: str) -> str:
	return 'impl ' + name + '{' + body + '}'

def impl_for(of: str, _for: str, body: str) -> str:
	return 'impl ' + of + ' for ' + _for + '{' + body + '}'

def trait(name: str, body: str) -> str:
	return 'trait ' + name + '{' + body + '}'

def match_dec(subject: str, cases: str, subject_get_type_str=False) -> str:
	return 'match ' + subject + ('.get_type_str()' if subject_get_type_str else '') + '{' + cases + '}'

def match_case(to: str, body: str) -> str:
	return to + '=>{' + body + '}'
