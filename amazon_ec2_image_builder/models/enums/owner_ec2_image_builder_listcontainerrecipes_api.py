from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OwnerEc2ImageBuilderListcontainerrecipesApi(str, Enum):
    """Returns container recipes belonging to the specified owner, that have been shared with you. You can omit this
    field to return container recipes belonging to your account. For container recipes, the valid owner values are Self,
    Shared, and Amazon."""

    SELF = "Self"
    SHARED = "Shared"
    AMAZON = "Amazon"
    THIRD_PARTY = "ThirdParty"
    AWS_MARKETPLACE = "AWSMarketplace"

    __str__ = str.__str__


OwnerEc2ImageBuilderListcontainerrecipesApiOrStr: TypeAlias = Annotated[
    OwnerEc2ImageBuilderListcontainerrecipesApi | str, open_enum_validator(OwnerEc2ImageBuilderListcontainerrecipesApi)
]
