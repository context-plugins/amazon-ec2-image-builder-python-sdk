from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContainerType(str, Enum):
    """Specifies the type of container, such as Docker."""

    DOCKER = "DOCKER"

    __str__ = str.__str__


ContainerTypeOrStr: TypeAlias = Annotated[ContainerType | str, open_enum_validator(ContainerType)]
