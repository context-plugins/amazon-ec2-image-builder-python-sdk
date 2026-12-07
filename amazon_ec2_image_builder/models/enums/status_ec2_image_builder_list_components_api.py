from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEc2ImageBuilderListComponentsApi(str, Enum):
    """Describes the current status of the component version."""

    DEPRECATED = "DEPRECATED"
    DISABLED = "DISABLED"
    ACTIVE = "ACTIVE"

    __str__ = str.__str__


StatusEc2ImageBuilderListComponentsApiOrStr: TypeAlias = Annotated[
    StatusEc2ImageBuilderListComponentsApi | str, open_enum_validator(StatusEc2ImageBuilderListComponentsApi)
]
