import argparse

from tanglepy_rs import TanglepyRs
from tanglepy_rs.std import import_std


def main():
	parser = argparse.ArgumentParser(
		prog='tprs',
		description='CLI tool for quickly transpiling Python to Rust.'
	)

	parser.add_argument('input_py')
	parser.add_argument('output_rs')

	args = parser.parse_args()
	input_path = args.input_py
	output_path = args.output_rs


	with open(input_path, 'r') as file:
		source = file.read()

	tangle = TanglepyRs(source)
	import_std(tangle)

	output = tangle.transpile()

	with open(output_path, 'w') as file:
		file.write(output)
