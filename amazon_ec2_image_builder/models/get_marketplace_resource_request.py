from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_get_marketplace_resource_request import ResourceTypeGetMarketplaceResourceRequestOrStr


class GetMarketplaceResourceRequest(SdkBaseModel):
    resource_type: ResourceTypeGetMarketplaceResourceRequestOrStr = Field(alias="resourceType")
    """Specifies which type of Amazon Web Services Marketplace resource Image Builder retrieves."""

    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) that uniquely identifies an Amazon Web Services Marketplace resource."""

    resource_location: Optional[str] = Field(default=UNSET, alias="resourceLocation")
    """The Amazon S3 location of the component artifact to retrieve, in s3://bucket/key form."""


class GetMarketplaceResourceRequestDict(TypedDict):
    resource_type: ResourceTypeGetMarketplaceResourceRequestOrStr
    resource_arn: str
    resource_location: NotRequired[str]
