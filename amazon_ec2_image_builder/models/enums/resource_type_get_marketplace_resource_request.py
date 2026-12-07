from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeGetMarketplaceResourceRequest(str, Enum):
    """Specifies which type of Amazon Web Services Marketplace resource Image Builder retrieves."""

    COMPONENT_DATA = "COMPONENT_DATA"
    COMPONENT_ARTIFACT = "COMPONENT_ARTIFACT"

    __str__ = str.__str__


ResourceTypeGetMarketplaceResourceRequestOrStr: TypeAlias = Annotated[
    ResourceTypeGetMarketplaceResourceRequest | str, open_enum_validator(ResourceTypeGetMarketplaceResourceRequest)
]
