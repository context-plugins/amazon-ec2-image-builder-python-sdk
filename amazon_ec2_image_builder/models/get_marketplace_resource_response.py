from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetMarketplaceResourceResponse(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The Amazon Resource Name (ARN) for the Amazon Web Services Marketplace resource that was requested."""

    url: Optional[str] = UNSET
    """A time-limited presigned URL for downloading the component artifact from Amazon S3."""

    data: Optional[str] = UNSET
    """Returns obfuscated data that contains the YAML content of the component."""


class GetMarketplaceResourceResponseDict(TypedDict):
    resource_arn: NotRequired[str]
    url: NotRequired[str]
    data: NotRequired[str]
