from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteDistributionConfigurationResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    distribution_configuration_arn: Optional[str] = Field(default=UNSET, alias="distributionConfigurationArn")
    """The Amazon Resource Name (ARN) of the distribution configuration that was deleted."""


class DeleteDistributionConfigurationResponseDict(TypedDict):
    request_id: NotRequired[str]
    distribution_configuration_arn: NotRequired[str]
