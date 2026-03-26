# MCP Student Sandbox

This repository contains four small Python exercises prepared for agent-based code improvement tasks.

## Files

- `spaghetti_logic.py`: refactored into smaller clean-code functions
- `failing_calculator.py`: fixed crash on zero values
- `secret_leak.py`: removed hard-coded secret handling
- `mystery_module.py`: documented quadratic equation solver

## Running examples

```bash
python failing_calculator.py
```

## `mystery_module.py`

`solve_quadratic(a, b, c)` solves a quadratic equation in the form `ax^2 + bx + c = 0`.

- Returns a tuple with two real roots when the discriminant is zero or positive
- Returns `None` when the equation has no real roots
- Raises `ValueError` when `a` is zero because the equation is no longer quadratic
