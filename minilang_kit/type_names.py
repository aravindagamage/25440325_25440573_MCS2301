"""Type names and the shared check used by both halves of the type checker."""
from .errors import TypeCheckError

INT, BOOL, FUN = "int", "bool", "int -> int"


def require(actual: str, wanted: str, what: str) -> None:
    """Report a type error unless `actual` is the wanted type."""
    if actual != wanted:
        raise TypeCheckError(f"{what} must be {wanted}, but it is {actual}")
