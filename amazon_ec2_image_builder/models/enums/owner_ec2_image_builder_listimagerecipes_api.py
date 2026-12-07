from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OwnerEc2ImageBuilderListimagerecipesApi(str, Enum):
    """You can specify the recipe owner to filter results by that owner. By default, this request will only show image
    recipes owned by your account. To filter by a different owner, specify one of the Valid Values that are listed for
    this parameter."""

    SELF = "Self"
    SHARED = "Shared"
    AMAZON = "Amazon"
    THIRD_PARTY = "ThirdParty"
    AWS_MARKETPLACE = "AWSMarketplace"

    __str__ = str.__str__


OwnerEc2ImageBuilderListimagerecipesApiOrStr: TypeAlias = Annotated[
    OwnerEc2ImageBuilderListimagerecipesApi | str, open_enum_validator(OwnerEc2ImageBuilderListimagerecipesApi)
]
