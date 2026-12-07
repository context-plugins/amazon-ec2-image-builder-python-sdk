from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeEc2ImageBuilderListComponentsApi(str, Enum):
    """The type of the component denotes whether the component is used to build the image or only to test it."""

    BUILD = "BUILD"
    TEST = "TEST"

    __str__ = str.__str__


TypeEc2ImageBuilderListComponentsApiOrStr: TypeAlias = Annotated[
    TypeEc2ImageBuilderListComponentsApi | str, open_enum_validator(TypeEc2ImageBuilderListComponentsApi)
]
