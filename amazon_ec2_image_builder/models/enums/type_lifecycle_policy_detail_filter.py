from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeLifecyclePolicyDetailFilter(str, Enum):
    """Filter resources based on either AGE or COUNT. You can only use the count filter with the DELETE action type."""

    AGE = "AGE"
    COUNT = "COUNT"

    __str__ = str.__str__


TypeLifecyclePolicyDetailFilterOrStr: TypeAlias = Annotated[
    TypeLifecyclePolicyDetailFilter | str, open_enum_validator(TypeLifecyclePolicyDetailFilter)
]
