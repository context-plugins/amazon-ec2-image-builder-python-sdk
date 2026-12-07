from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateDistributionConfigurationResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The client token that uniquely identifies the request."""

    distribution_configuration_arn: Optional[str] = Field(default=UNSET, alias="distributionConfigurationArn")
    """The Amazon Resource Name (ARN) of the distribution configuration that was created by this request."""


class CreateDistributionConfigurationResponseDict(TypedDict):
    request_id: NotRequired[str]
    client_token: NotRequired[str]
    distribution_configuration_arn: NotRequired[str]
