from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImageStatus(str, Enum):
    """The status that the image had when the failure occurred. This indicates the stage of the image creation process
    where the image failed, for example BUILDING or DISTRIBUTING."""

    PENDING = "PENDING"
    CREATING = "CREATING"
    BUILDING = "BUILDING"
    TESTING = "TESTING"
    DISTRIBUTING = "DISTRIBUTING"
    INTEGRATING = "INTEGRATING"
    AVAILABLE = "AVAILABLE"
    CANCELLED = "CANCELLED"
    FAILED = "FAILED"
    DEPRECATED = "DEPRECATED"
    DELETED = "DELETED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


ImageStatusOrStr: TypeAlias = Annotated[ImageStatus | str, open_enum_validator(ImageStatus)]
