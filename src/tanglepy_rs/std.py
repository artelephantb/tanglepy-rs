'''Standard stuff like print()'''


from tanglepy_rs import TanglepyRs, rsgen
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

	tangle.register_type_into('None', 'None')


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


def _get_type_str_for(_for: str) -> str:
	return rsgen.impl_for('GetTypeStr', _for,
		rsgen.dec_fn('get_type_str', '&self', '&\'static str', body='"' + _for + '"', is_public=False)
	)

def import_get_type(tangle: TanglepyRs) -> None:
	tangle.preplacement += rsgen.trait('GetTypeStr',
		rsgen.dec_fn('get_type_str', '&self', '&\'static str', is_public=False) + ';'
	)

	tangle.preplacement += _get_type_str_for('i64')
	tangle.preplacement += _get_type_str_for('i8')
	tangle.preplacement += _get_type_str_for('i16')
	tangle.preplacement += _get_type_str_for('i32')
	tangle.preplacement += _get_type_str_for('i128')

	tangle.preplacement += _get_type_str_for('f64')
	tangle.preplacement += _get_type_str_for('f16')
	tangle.preplacement += _get_type_str_for('f32')

	tangle.preplacement += _get_type_str_for('u64')
	tangle.preplacement += _get_type_str_for('u8')
	tangle.preplacement += _get_type_str_for('u16')
	tangle.preplacement += _get_type_str_for('u32')
	tangle.preplacement += _get_type_str_for('u128')

	tangle.preplacement += _get_type_str_for('String')

	tangle.preplacement += _get_type_str_for('bool')

	tangle.register_macro('get_type_str', get_type_str_macro)

def get_type_str_macro(tangle: TanglepyRs, args: list) -> str:
	return args[0] + '.get_type_str()'
