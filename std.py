from tanglepyrs import TanglepyRs


def import_std(to: TanglepyRs) -> None:
	to.register_macro('print', print_macro)


def print_macro(args: list) -> str:
	final = 'println!('
	for idx, arg in enumerate(args):
		# Assume it is always constant str
		final += '"' + arg.value
		if idx == 0:
			final += ' {}' * (len(args) - 1)
		final += '"'
		if idx < len(args) - 1:
			final += ','

	final += ')'

	return final
