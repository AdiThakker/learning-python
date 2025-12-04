
# app.py

from datetime import datetime

def greet(name: str) -> str:
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"[{now}] Hello, {name} 👋"

def square_all(values: list[int]) -> list[int]:
    return [v * v for v in values]

def process(values: list[int]) -> list[int]:
    squared = square_all(values)
    return [v for v in squared if v > 10]

if __name__ == "__main__":
    print(greet("Adi"))
    print(process([1, 2, 3, 4, 5]))

