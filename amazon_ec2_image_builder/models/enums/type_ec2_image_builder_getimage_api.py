from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeEc2ImageBuilderGetimageApi(str, Enum):
    """Specifies whether this image produces an AMI or a container image."""

    AMI = "AMI"
    DOCKER = "DOCKER"

    __str__ = str.__str__


TypeEc2ImageBuilderGetimageApiOrStr: TypeAlias = Annotated[
    TypeEc2ImageBuilderGetimageApi | str, open_enum_validator(TypeEc2ImageBuilderGetimageApi)
]
