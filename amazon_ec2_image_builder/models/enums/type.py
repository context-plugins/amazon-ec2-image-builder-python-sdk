from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """The component type specifies whether Image Builder uses the component to build the image or only to test it."""

    BUILD = "BUILD"
    TEST = "TEST"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
