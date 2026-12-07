from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeEc2ImageBuilderGetworkflowexecutionApi(str, Enum):
    """The type of workflow that Image Builder ran for the specified runtime instance of the workflow."""

    BUILD = "BUILD"
    TEST = "TEST"
    DISTRIBUTION = "DISTRIBUTION"

    __str__ = str.__str__


TypeEc2ImageBuilderGetworkflowexecutionApiOrStr: TypeAlias = Annotated[
    TypeEc2ImageBuilderGetworkflowexecutionApi | str, open_enum_validator(TypeEc2ImageBuilderGetworkflowexecutionApi)
]
