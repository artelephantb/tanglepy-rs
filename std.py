from tanglepyrs import TanglepyRs
import ast


def import_std(tangle: TanglepyRs) -> None:
	tangle.register_macro('print', print_macro)


def print_macro(tangle: TanglepyRs, args: list) -> str:
	final = 'println!('
	for idx, arg in enumerate(args):
		if idx == 0:
			if type(arg) == ast.Constant and type(arg.value) == str:
				final += '"' + arg.value
				final += ' {}' * (len(args) - 1)
				final += '"'
			else:
				final += '"{}",'
				final += tangle.evaluate(arg)
		else:
			final += tangle.evaluate(arg)
		if idx < len(args) - 1:
			final += ','

	final += ')'

	return final
