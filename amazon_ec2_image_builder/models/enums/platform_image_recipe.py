from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlatformImageRecipe(str, Enum):
    """The platform of the image recipe."""

    WINDOWS = "Windows"
    LINUX = "Linux"
    MAC_OS = "macOS"

    __str__ = str.__str__


PlatformImageRecipeOrStr: TypeAlias = Annotated[PlatformImageRecipe | str, open_enum_validator(PlatformImageRecipe)]
