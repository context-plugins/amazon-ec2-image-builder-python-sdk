from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlatformEc2ImageBuilderImportvmimageApi(str, Enum):
    """The operating system platform for the imported VM."""

    WINDOWS = "Windows"
    LINUX = "Linux"
    MAC_OS = "macOS"

    __str__ = str.__str__


PlatformEc2ImageBuilderImportvmimageApiOrStr: TypeAlias = Annotated[
    PlatformEc2ImageBuilderImportvmimageApi | str, open_enum_validator(PlatformEc2ImageBuilderImportvmimageApi)
]
