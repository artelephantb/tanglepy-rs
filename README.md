# Tanglepy rs (0.0.3)
A not very great transpiler of python to rust.

Convert this:
```python
def fib(n: int) -> int: # Sorry, we must specify types
	if n <= 1:
		return n
	return fib(n - 1) + fib(n - 2)

idx = 0
while idx < 8 + 1:
	print(fib(idx))
	idx += 1
```

...To this:
```rust
pub fn fib(n:i64)->i64{if n<=1{return n}return fib(n-1)+fib(n-2)}pub fn main(){let mut idx=0;while idx<8+1{println!("{}",fib(idx));idx+=1}}
```

## Install
```shell
pip install tanglepy-rs
```

## Demos:
- [`demos/fibonacci/`](demos/fibonacci/)
- [`demos/classes/`](demos/classes/)
- [`demos/match_statements/`](demos/match_statements/)
- [`demos/match_classes/`](demos/match_classes/)

*\*Demos may be under different licenses*
