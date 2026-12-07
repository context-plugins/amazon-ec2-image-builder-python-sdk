from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeEc2ImageBuilderImportcomponentApi(str, Enum):
    """The type of the component denotes whether the component is used to build the image, or only to test it."""

    BUILD = "BUILD"
    TEST = "TEST"

    __str__ = str.__str__


TypeEc2ImageBuilderImportcomponentApiOrStr: TypeAlias = Annotated[
    TypeEc2ImageBuilderImportcomponentApi | str, open_enum_validator(TypeEc2ImageBuilderImportcomponentApi)
]
