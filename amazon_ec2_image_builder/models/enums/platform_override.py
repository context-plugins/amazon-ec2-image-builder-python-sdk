from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlatformOverride(str, Enum):
    """Specifies the operating system platform when you use a custom base image. Container recipes support only the
    Linux and Windows platforms."""

    WINDOWS = "Windows"
    LINUX = "Linux"
    MAC_OS = "macOS"

    __str__ = str.__str__


PlatformOverrideOrStr: TypeAlias = Annotated[PlatformOverride | str, open_enum_validator(PlatformOverride)]
