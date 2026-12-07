from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeCreateWorkflowRequest(str, Enum):
    """The image creation stage that this workflow applies to. Image Builder validates the workflow document steps
    against the stage you specify."""

    BUILD = "BUILD"
    TEST = "TEST"
    DISTRIBUTION = "DISTRIBUTION"

    __str__ = str.__str__


TypeCreateWorkflowRequestOrStr: TypeAlias = Annotated[
    TypeCreateWorkflowRequest | str, open_enum_validator(TypeCreateWorkflowRequest)
]
