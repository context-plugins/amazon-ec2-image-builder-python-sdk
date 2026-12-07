from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .infrastructure_configuration import InfrastructureConfiguration, InfrastructureConfigurationDict


class GetInfrastructureConfigurationResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    infrastructure_configuration: Optional[InfrastructureConfiguration] = Field(
        default=UNSET, alias="infrastructureConfiguration"
    )


class GetInfrastructureConfigurationResponseDict(TypedDict):
    request_id: NotRequired[str]
    infrastructure_configuration: NotRequired[InfrastructureConfigurationDict]
