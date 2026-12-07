from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .distribution_configuration_summary import DistributionConfigurationSummary, DistributionConfigurationSummaryDict


class ListDistributionConfigurationsResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    distribution_configuration_summary_list: Optional[list[DistributionConfigurationSummary]] = Field(
        default=UNSET, alias="distributionConfigurationSummaryList"
    )
    """The list of distributions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListDistributionConfigurationsResponseDict(TypedDict):
    request_id: NotRequired[str]
    distribution_configuration_summary_list: NotRequired[list[DistributionConfigurationSummaryDict]]
    next_token: NotRequired[str]
