from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlatformEc2ImageBuilderImportcomponentApi(str, Enum):
    """The platform of the component."""

    WINDOWS = "Windows"
    LINUX = "Linux"
    MAC_OS = "macOS"

    __str__ = str.__str__


PlatformEc2ImageBuilderImportcomponentApiOrStr: TypeAlias = Annotated[
    PlatformEc2ImageBuilderImportcomponentApi | str, open_enum_validator(PlatformEc2ImageBuilderImportcomponentApi)
]
