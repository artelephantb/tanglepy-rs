# Tanglepy rs
A not very great transpiler of python to rust.

This:
```python
def fib(n: int) -> int:
	if n <= 1:
		return n
	return fib(n - 1) + fib(n - 2)

idx = 0
while idx < 8 + 1:
	print(fib(idx))
	idx += 1
```

Turns into this:
```rust
pub fn fib(n:i64)->i64{if n<=1{return n}return fib(n-1)+fib(n-2)}pub fn main(){let mut idx=0;while idx<8+1{println!("{}",fib(idx));idx+=1}}
```
