from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeEc2ImageBuilderOperationsApi(str, Enum):
    """Specifies the lifecycle action to take. DELETE deletes the image resource and, with includeResources, also
    removes distributed AMIs, snapshots, or container images. DEPRECATE and DISABLE set the corresponding status on the
    image resource and, if includeResources.amis is set, on its distributed AMIs."""

    DELETE = "DELETE"
    DEPRECATE = "DEPRECATE"
    DISABLE = "DISABLE"

    __str__ = str.__str__


TypeEc2ImageBuilderOperationsApiOrStr: TypeAlias = Annotated[
    TypeEc2ImageBuilderOperationsApi | str, open_enum_validator(TypeEc2ImageBuilderOperationsApi)
]
