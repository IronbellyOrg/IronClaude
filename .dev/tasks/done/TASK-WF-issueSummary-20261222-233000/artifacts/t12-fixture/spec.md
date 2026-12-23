# Greeting function spec

Source: live acceptance fixture for issue 1361 (a tiny spec; no code exists for it).

## Requirements

- REQ-1: A function `greet(name)` returns the text `Hello, <name>!` for a non-empty name.
- REQ-2: `greet("")` returns the text `Hello, world!`.

## Constraints

- The function lives in one Python file `greeting.py` and uses no third-party package.
