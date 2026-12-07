from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeEc2ImageBuilderListworkflowexecutionsApi(str, Enum):
    """Indicates what type of workflow that Image Builder ran for this runtime instance of the workflow."""

    BUILD = "BUILD"
    TEST = "TEST"
    DISTRIBUTION = "DISTRIBUTION"

    __str__ = str.__str__


TypeEc2ImageBuilderListworkflowexecutionsApiOrStr: TypeAlias = Annotated[
    TypeEc2ImageBuilderListworkflowexecutionsApi | str,
    open_enum_validator(TypeEc2ImageBuilderListworkflowexecutionsApi),
]
