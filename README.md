# CodeToAGI — Episode 29 Challenge Solution

**Topic:** `*args & **kwargs` — Master Function Packing

## Challenge Completed ✅

This repository contains the complete solution for the coding challenge from **Episode 29** of CodeToAGI.

### Features Implemented

1. **`merge_configs(*configs)`**
   - Accepts any number of dictionaries as positional arguments
   - Later configs override earlier ones
   - Clean and efficient using `.update()`

2. **`@trace` Decorator**
   - Universal decorator using `*args` and `**kwargs`
   - Works with **any** function signature
   - Logs function name, arguments, and keyword arguments

3. **`EventBus` Class**
   - `register(event_name, handler)`
   - `emit(event_name, *args, **kwargs)`
   - Proper argument forwarding using `*args` and `**kwargs`

4. **Full Type Hints** + **mypy --strict** compliant

---

### How to Run

```bash
# Install dependencies (if needed)
pip install mypy

# Run the solution
python challenge_solution.py

# Type checking
mypy --strict challenge_solution.py
