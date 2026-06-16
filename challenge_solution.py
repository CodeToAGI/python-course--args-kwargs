"""
CodeToAGI — Episode 29 Challenge Solution
*args & **kwargs Flexible Function Toolkit
"""

from typing import Any, Callable, Dict, List, TypeVar, ParamSpec
import functools

P = ParamSpec("P")
R = TypeVar("R")


# ====================== 1. merge_configs ======================
def merge_configs(*configs: Dict[str, Any]) -> Dict[str, Any]:
    """
    Merge multiple configuration dictionaries.
    Later dictionaries override earlier ones.
    """
    result: Dict[str, Any] = {}
    for config in configs:
        result.update(config)
    return result


# ====================== 2. @trace decorator ======================
def trace(func: Callable[P, R]) -> Callable[P, R]:
    """Universal decorator that logs function name, args, and kwargs."""
    @functools.wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        print(f"[TRACE] Calling {func.__name__}")
        print(f"  args   = {args}")
        print(f"  kwargs = {kwargs}")
        return func(*args, **kwargs)

    return wrapper


# ====================== 3. EventBus ======================
class EventBus:
    """Simple event bus using *args and **kwargs forwarding."""

    def __init__(self) -> None:
        self.handlers: Dict[str, List[Callable[..., Any]]] = {}

    def register(self, event_name: str, handler: Callable[..., Any]) -> None:
        """Register a handler for an event."""
        if event_name not in self.handlers:
            self.handlers[event_name] = []
        self.handlers[event_name].append(handler)

    def emit(self, event_name: str, *args: Any, **kwargs: Any) -> None:
        """Trigger all handlers for the given event."""
        if event_name in self.handlers:
            for handler in self.handlers[event_name]:
                handler(*args, **kwargs)


# ====================== Testing the solution ======================

if __name__ == "__main__":
    print("=== Testing merge_configs ===")
    cfg1 = {"debug": False, "timeout": 30}
    cfg2 = {"debug": True, "port": 8080}
    cfg3 = {"timeout": 60, "host": "localhost"}

    merged = merge_configs(cfg1, cfg2, cfg3)
    print(merged)
    # Expected: {'debug': True, 'timeout': 60, 'port': 8080, 'host': 'localhost'}

    print("\n=== Testing @trace decorator ===")

    @trace
    def add(a: int, b: int, multiplier: int = 1) -> int:
        return a + b * multiplier

    result = add(5, 3, multiplier=2)
    print(f"Result: {result}\n")

    print("=== Testing EventBus ===")
    bus = EventBus()

    def on_user_login(username: str, **extra):
        print(f"👤 User logged in: {username} | Extra: {extra}")

    def on_data_received(data: dict):
        print(f"📡 Data received: {data}")

    bus.register("user_login", on_user_login)
    bus.register("data_received", on_data_received)

    bus.emit("user_login", "mahaz", role="admin", ip="192.168.1.1")
    bus.emit("data_received", {"temperature": 25, "humidity": 60})

    print("\n✅ All challenges completed successfully!")
