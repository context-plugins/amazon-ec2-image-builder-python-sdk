from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeBuild(str, Enum):
    """The image creation stage that this workflow applies to."""

    BUILD = "BUILD"
    TEST = "TEST"
    DISTRIBUTION = "DISTRIBUTION"

    __str__ = str.__str__


TypeBuildOrStr: TypeAlias = Annotated[TypeBuild | str, open_enum_validator(TypeBuild)]
