
class TangleError(Exception):
	def __init__(self, line: int, message: str) -> None:
		super().__init__(message)
		self.line = line
		self.message = message

	def __str__(self) -> str:
		return f'[ln {self.line}] {self.message}'


class TangleNotImplemented(Exception):
	def __init__(self, line: int, message: str) -> None:
		super().__init__(message)
		self.line = line
		self.message = message

	def __str__(self) -> str:
		return f'[ln {self.line}] {self.message}'
