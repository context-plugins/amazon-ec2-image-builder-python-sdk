from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OwnerEc2ImageBuilderOperationsApi(str, Enum):
    """Filters results based on the workflow owner. By default, this request returns the workflows that your account
    owns (Self). Specify Amazon to list the workflows that Image Builder manages. Image Builder rejects the Shared and
    ThirdParty owner values for workflows, and AWSMarketplace returns no results."""

    SELF = "Self"
    SHARED = "Shared"
    AMAZON = "Amazon"
    THIRD_PARTY = "ThirdParty"
    AWS_MARKETPLACE = "AWSMarketplace"

    __str__ = str.__str__


OwnerEc2ImageBuilderOperationsApiOrStr: TypeAlias = Annotated[
    OwnerEc2ImageBuilderOperationsApi | str, open_enum_validator(OwnerEc2ImageBuilderOperationsApi)
]
