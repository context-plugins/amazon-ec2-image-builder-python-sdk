from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEc2ImageBuilderUpdateimagepipelineApi(str, Enum):
    """The status of the image pipeline. Defaults to ENABLED when omitted. To keep a pipeline disabled, include this
    property set to DISABLED in your update request."""

    DISABLED = "DISABLED"
    ENABLED = "ENABLED"

    __str__ = str.__str__


StatusEc2ImageBuilderUpdateimagepipelineApiOrStr: TypeAlias = Annotated[
    StatusEc2ImageBuilderUpdateimagepipelineApi | str, open_enum_validator(StatusEc2ImageBuilderUpdateimagepipelineApi)
]
