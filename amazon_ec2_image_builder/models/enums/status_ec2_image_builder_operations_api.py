from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEc2ImageBuilderOperationsApi(str, Enum):
    """The runtime status of the lifecycle execution."""

    IN_PROGRESS = "IN_PROGRESS"
    CANCELLED = "CANCELLED"
    CANCELLING = "CANCELLING"
    FAILED = "FAILED"
    SUCCESS = "SUCCESS"
    PENDING = "PENDING"

    __str__ = str.__str__


StatusEc2ImageBuilderOperationsApiOrStr: TypeAlias = Annotated[
    StatusEc2ImageBuilderOperationsApi | str, open_enum_validator(StatusEc2ImageBuilderOperationsApi)
]
