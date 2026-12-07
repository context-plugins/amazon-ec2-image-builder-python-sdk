from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OwnerEc2ImageBuilderListImagesApi(str, Enum):
    """Filters the list to images owned by you, by Amazon, or shared with you by other accounts. By default, only your
    account's images are returned."""

    SELF = "Self"
    SHARED = "Shared"
    AMAZON = "Amazon"
    THIRD_PARTY = "ThirdParty"
    AWS_MARKETPLACE = "AWSMarketplace"

    __str__ = str.__str__


OwnerEc2ImageBuilderListImagesApiOrStr: TypeAlias = Annotated[
    OwnerEc2ImageBuilderListImagesApi | str, open_enum_validator(OwnerEc2ImageBuilderListImagesApi)
]
