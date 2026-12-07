from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlatformEc2ImageBuilderGetcontainerrecipeApi(str, Enum):
    """The system platform for the container. Container recipes support only the Linux and Windows platforms."""

    WINDOWS = "Windows"
    LINUX = "Linux"
    MAC_OS = "macOS"

    __str__ = str.__str__


PlatformEc2ImageBuilderGetcontainerrecipeApiOrStr: TypeAlias = Annotated[
    PlatformEc2ImageBuilderGetcontainerrecipeApi | str,
    open_enum_validator(PlatformEc2ImageBuilderGetcontainerrecipeApi),
]
