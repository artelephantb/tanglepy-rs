import os
import subprocess
import time

import argparse
import tomllib

from tanglepy_rs import TanglepyRs
from tanglepy_rs.std import import_std


def write_cargo_file(path: str, name: str, version: str, edition: str) -> None:
	with open(os.path.join(path, 'Cargo.toml'), 'w') as file:
		file.write(f'''[package]
name = "{name}"
version = "{version}"
edition = "{edition}"

[dependencies]
''')

def transpile(input_path: str, output_path: str, entry_file: str, use_std=True) -> None:
	try:
		files = os.listdir(input_path)
	except FileNotFoundError:
		print('Unable to find src/ directory in \'' + input_path + '\'')
		exit(1)

	entry_tangle: TanglepyRs
	with open(os.path.join(input_path, entry_file), 'r') as file:
		entry_tangle = TanglepyRs(file.read())

	for file_path in files:
		name = file_path.removesuffix('.py')

		if file_path == entry_file: continue

		tangle: TanglepyRs
		with open(os.path.join(input_path, file_path), 'r') as file:
			tangle = TanglepyRs(file.read())
		if use_std: import_std(tangle)
		with open(os.path.join(output_path, name + '.rs'), 'w') as file:
			file.write(tangle.transpile())

		entry_tangle.import_exports(name, tangle.scope)

	if use_std: import_std(entry_tangle)
	with open(os.path.join(output_path, 'main.rs'), 'w') as file:
		file.write(entry_tangle.transpile())

def run(path: str) -> None:
	process = subprocess.Popen(['cargo', 'run'], cwd=path)
	while process.poll() == None:
		time.sleep(0.2)

def build(path: str) -> None:
	process = subprocess.Popen(['cargo', 'build'], cwd=path)
	while process.poll() == None:
		time.sleep(0.2)


def main() -> None:
	parser = argparse.ArgumentParser(
		prog='tprs',
		description='CLI tool for quickly transpiling Python to Rust.'
	)

	parser.add_argument('-r', '--run', action='store_true')
	parser.add_argument('-b', '--build', action='store_true')
	parser.add_argument('-t', '--transpile', action='store_true')

	args = parser.parse_args()
	is_run = args.run
	is_build = args.build
	is_transpile = args.transpile

	input_path = os.path.join(os.getcwd(), 'src')
	output_path = os.path.join(os.getcwd(), 'tpyrs_export')
	try:
		os.mkdir(output_path)
	except FileExistsError:
		pass

	try:
		os.mkdir(os.path.join(output_path, 'src'))
	except FileExistsError:
		pass

	with open(os.path.join(os.getcwd(), 'config.toml'), 'rb') as file:
		config = tomllib.load(file)

	name = config['project']['name']
	version = config['project']['version']
	rust_edition = config['project']['rust_edition']

	write_cargo_file(output_path, name, version, rust_edition)

	if is_run and is_build and is_transpile:
		print('tprs: error: only can be run or build, not both')
		exit(1)
	elif is_run:
		transpile(input_path, os.path.join(output_path, 'src'), 'main.py')
		run(output_path)
	elif is_build:
		transpile(input_path, os.path.join(output_path, 'src'), 'main.py')
		build(output_path)
	elif is_transpile:
		transpile(input_path, os.path.join(output_path, 'src'), 'main.py')
