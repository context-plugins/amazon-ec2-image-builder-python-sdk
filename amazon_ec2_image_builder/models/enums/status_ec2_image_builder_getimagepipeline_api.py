from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEc2ImageBuilderGetimagepipelineApi(str, Enum):
    """The status of the image pipeline. A disabled pipeline doesn't run on its schedule, but you can still start builds
    manually. Image Builder can also disable a pipeline automatically when consecutive scheduled builds fail."""

    DISABLED = "DISABLED"
    ENABLED = "ENABLED"

    __str__ = str.__str__


StatusEc2ImageBuilderGetimagepipelineApiOrStr: TypeAlias = Annotated[
    StatusEc2ImageBuilderGetimagepipelineApi | str, open_enum_validator(StatusEc2ImageBuilderGetimagepipelineApi)
]
