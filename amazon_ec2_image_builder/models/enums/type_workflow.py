from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeWorkflow(str, Enum):
    """The image creation stage that the workflow applies to."""

    BUILD = "BUILD"
    TEST = "TEST"
    DISTRIBUTION = "DISTRIBUTION"

    __str__ = str.__str__


TypeWorkflowOrStr: TypeAlias = Annotated[TypeWorkflow | str, open_enum_validator(TypeWorkflow)]
