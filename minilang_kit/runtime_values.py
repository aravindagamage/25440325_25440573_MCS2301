"""Function values and run-time type checks used by the interpreter.

Integers and booleans are Python int and bool values.
"""
from dataclasses import dataclass

from .ast_nodes import Node
from .errors import RuntimeErrorML


@dataclass
class Function:
    """A function value <param, body, env>. env is the defining environment,
    which only static scoping uses."""
    param: str
    body: Node
    env: dict


def need_int(value, what: str) -> int:
    """The type checker assumes static scoping, so under dynamic scoping a
    name can still turn out to have the wrong type at run time."""
    if type(value) is not int:
        raise RuntimeErrorML(f"{what} is not an int")
    return value


def need_bool(value, what: str) -> bool:
    if type(value) is not bool:
        raise RuntimeErrorML(f"{what} is not a bool")
    return value
