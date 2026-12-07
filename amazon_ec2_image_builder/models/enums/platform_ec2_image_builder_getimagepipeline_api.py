from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlatformEc2ImageBuilderGetimagepipelineApi(str, Enum):
    """The platform of the image pipeline, inherited from the recipe that the pipeline uses."""

    WINDOWS = "Windows"
    LINUX = "Linux"
    MAC_OS = "macOS"

    __str__ = str.__str__


PlatformEc2ImageBuilderGetimagepipelineApiOrStr: TypeAlias = Annotated[
    PlatformEc2ImageBuilderGetimagepipelineApi | str, open_enum_validator(PlatformEc2ImageBuilderGetimagepipelineApi)
]
