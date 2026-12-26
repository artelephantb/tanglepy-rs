'''Standard stuff like print()'''


from tanglepy_rs import TanglepyRs
import ast


def import_std(tangle: TanglepyRs) -> None:
	tangle.register_macro('print', print_macro)
	tangle.register_macro('open', open_macro)

	tangle.register_type_into('int', 'i64')
	tangle.register_type_into('int8', 'i8') # Fine-control
	tangle.register_type_into('int16', 'i16') # Fine-control
	tangle.register_type_into('int32', 'i32') # Fine-control
	tangle.register_type_into('int128', 'i128') # Fine-control

	tangle.register_type_into('float', 'f64')
	tangle.register_type_into('float16', 'f16') # Fine-control
	tangle.register_type_into('float32', 'f32') # Fine-control

	tangle.register_type_into('uint', 'u64') # Fine-control
	tangle.register_type_into('uint8', 'u8') # Fine-control
	tangle.register_type_into('uint16', 'u16') # Fine-control
	tangle.register_type_into('uint32', 'u32') # Fine-control
	tangle.register_type_into('uint128', 'u128') # Fine-control

	tangle.register_type_into('str', 'String')

	tangle.register_type_into('bool', 'bool')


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

def open_macro(tangle: TanglepyRs, body: str, args: list) -> str:
	raise Warning('Open function is not implemented')
