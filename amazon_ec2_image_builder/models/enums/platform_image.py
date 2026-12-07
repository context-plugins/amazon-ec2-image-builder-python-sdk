from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlatformImage(str, Enum):
    """The image operating system platform, such as Linux or Windows."""

    WINDOWS = "Windows"
    LINUX = "Linux"
    MAC_OS = "macOS"

    __str__ = str.__str__


PlatformImageOrStr: TypeAlias = Annotated[PlatformImage | str, open_enum_validator(PlatformImage)]
