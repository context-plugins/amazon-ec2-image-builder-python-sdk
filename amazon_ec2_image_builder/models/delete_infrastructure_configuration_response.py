from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteInfrastructureConfigurationResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    infrastructure_configuration_arn: Optional[str] = Field(default=UNSET, alias="infrastructureConfigurationArn")
    """The Amazon Resource Name (ARN) of the infrastructure configuration that was deleted."""


class DeleteInfrastructureConfigurationResponseDict(TypedDict):
    request_id: NotRequired[str]
    infrastructure_configuration_arn: NotRequired[str]
