from collections.abc import Callable


def name_validator(max_length: int = 40, min_length: int = 1) -> Callable[[str], str]:
    """Return a validator function for name fields (compatible with reqparse ``type=``)."""

    def _validate(name: str) -> str:
        if not name or len(name) < min_length or len(name) > max_length:
            raise ValueError(f"Name must be between {min_length} to {max_length} characters.")
        return name

    return _validate


def description_validator(max_length: int = 400) -> Callable[[str], str]:
    """Return a validator function for description fields (compatible with reqparse ``type=``)."""

    def _validate(description: str) -> str:
        if description and len(description) > max_length:
            raise ValueError(f"Description cannot exceed {max_length} characters.")
        return description

    return _validate
