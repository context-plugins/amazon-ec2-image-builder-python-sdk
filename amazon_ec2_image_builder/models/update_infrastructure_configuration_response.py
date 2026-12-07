from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateInfrastructureConfigurationResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The client token that uniquely identifies the request."""

    infrastructure_configuration_arn: Optional[str] = Field(default=UNSET, alias="infrastructureConfigurationArn")
    """The Amazon Resource Name (ARN) of the infrastructure configuration that was updated by this request."""


class UpdateInfrastructureConfigurationResponseDict(TypedDict):
    request_id: NotRequired[str]
    client_token: NotRequired[str]
    infrastructure_configuration_arn: NotRequired[str]
