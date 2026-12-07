from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEc2ImageBuilderGetComponentApi(str, Enum):
    """The current state of the component. Components with a status of DEPRECATED or DISABLED can't be added to new
    recipes."""

    DEPRECATED = "DEPRECATED"
    DISABLED = "DISABLED"
    ACTIVE = "ACTIVE"

    __str__ = str.__str__


StatusEc2ImageBuilderGetComponentApiOrStr: TypeAlias = Annotated[
    StatusEc2ImageBuilderGetComponentApi | str, open_enum_validator(StatusEc2ImageBuilderGetComponentApi)
]
