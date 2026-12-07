from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .infrastructure_configuration_summary import (
    InfrastructureConfigurationSummary,
    InfrastructureConfigurationSummaryDict,
)


class ListInfrastructureConfigurationsResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    infrastructure_configuration_summary_list: Optional[list[InfrastructureConfigurationSummary]] = Field(
        default=UNSET, alias="infrastructureConfigurationSummaryList"
    )
    """The list of infrastructure configurations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListInfrastructureConfigurationsResponseDict(TypedDict):
    request_id: NotRequired[str]
    infrastructure_configuration_summary_list: NotRequired[list[InfrastructureConfigurationSummaryDict]]
    next_token: NotRequired[str]
