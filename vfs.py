class VFs:
	'''Virtual file system to transpile multiple Python files'''

	def __init__(self, main_content: str) -> None:
		self.bucket = {
			'__main__.py': main_content
		}

	def create_file(self, path: str, content: str) -> None:
		self.bucket[path] = content

	def load_file(self, os_path: str, v_path: str) -> None:
		'''Loads a file from the real file system'''
		with open(os_path, 'r') as file:
			self.create_file(v_path, file.read())


	def read_file(self, path: str) -> str:
		return self.bucket[path]


	def ls(self) -> list:
		'''Lists every file'''
		return list(self.bucket.keys())

	def fancy_ls(self) -> str:
		'''Returns formatted version of ls()'''
		return '\n'.join(self.bucket.keys())
