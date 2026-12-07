from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlatformEc2ImageBuilderListImagesApi(str, Enum):
    """The operating system platform of the image version, for example "Windows" or "Linux"."""

    WINDOWS = "Windows"
    LINUX = "Linux"
    MAC_OS = "macOS"

    __str__ = str.__str__


PlatformEc2ImageBuilderListImagesApiOrStr: TypeAlias = Annotated[
    PlatformEc2ImageBuilderListImagesApi | str, open_enum_validator(PlatformEc2ImageBuilderListImagesApi)
]
