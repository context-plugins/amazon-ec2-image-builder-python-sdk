from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusResourceState(str, Enum):
    """The status to which you want to move the image resource. Set the status to AVAILABLE to restore an image that's
    currently deprecated or disabled."""

    AVAILABLE = "AVAILABLE"
    DELETED = "DELETED"
    DEPRECATED = "DEPRECATED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusResourceStateOrStr: TypeAlias = Annotated[StatusResourceState | str, open_enum_validator(StatusResourceState)]
