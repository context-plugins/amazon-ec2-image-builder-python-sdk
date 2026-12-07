from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImageSource(str, Enum):
    """The origin of the base image that Image Builder used to build this image."""

    AMAZON_MANAGED = "AMAZON_MANAGED"
    AWS_MARKETPLACE = "AWS_MARKETPLACE"
    IMPORTED = "IMPORTED"
    CUSTOM = "CUSTOM"

    __str__ = str.__str__


ImageSourceOrStr: TypeAlias = Annotated[ImageSource | str, open_enum_validator(ImageSource)]
