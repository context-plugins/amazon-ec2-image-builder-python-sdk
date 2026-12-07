from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Owner(str, Enum):
    """Filters results based on the type of owner for the component. By default, this request returns a list of
    components that your account owns. To see results for other types of owners, you can specify components that Amazon
    manages, components from the Amazon Web Services Marketplace, third party components, or components that other
    accounts have shared with you."""

    SELF = "Self"
    SHARED = "Shared"
    AMAZON = "Amazon"
    THIRD_PARTY = "ThirdParty"
    AWS_MARKETPLACE = "AWSMarketplace"

    __str__ = str.__str__


OwnerOrStr: TypeAlias = Annotated[Owner | str, open_enum_validator(Owner)]
