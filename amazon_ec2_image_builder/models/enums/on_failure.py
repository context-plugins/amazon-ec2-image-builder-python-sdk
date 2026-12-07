from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OnFailure(str, Enum):
    """The action to take if the workflow fails. With CONTINUE, a failed workflow is logged and image creation proceeds
    to the next workflow. If you don't set a value, the image build fails when the workflow fails. You can only set this
    property for test workflows."""

    CONTINUE = "CONTINUE"
    ABORT = "ABORT"

    __str__ = str.__str__


OnFailureOrStr: TypeAlias = Annotated[OnFailure | str, open_enum_validator(OnFailure)]
