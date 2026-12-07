from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .distribution_configuration import DistributionConfiguration, DistributionConfigurationDict


class GetDistributionConfigurationResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    distribution_configuration: Optional[DistributionConfiguration] = Field(
        default=UNSET, alias="distributionConfiguration"
    )


class GetDistributionConfigurationResponseDict(TypedDict):
    request_id: NotRequired[str]
    distribution_configuration: NotRequired[DistributionConfigurationDict]
