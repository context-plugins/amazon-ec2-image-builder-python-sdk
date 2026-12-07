from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEc2ImageBuilderGetimageApi(str, Enum):
    """The status of the image. A new image moves through build, test, and distribution statuses during creation, and
    ends in the AVAILABLE, FAILED, or CANCELLED state. The DEPRECATED, DISABLED, and DELETED statuses come from later
    resource management actions."""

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


StatusEc2ImageBuilderGetimageApiOrStr: TypeAlias = Annotated[
    StatusEc2ImageBuilderGetimageApi | str, open_enum_validator(StatusEc2ImageBuilderGetimageApi)
]
