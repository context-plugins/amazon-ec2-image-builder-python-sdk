from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .distribution import Distribution, DistributionDict


class UpdateDistributionConfigurationRequest(SdkBaseModel):
    distribution_configuration_arn: str = Field(alias="distributionConfigurationArn")
    """The Amazon Resource Name (ARN) of the distribution configuration that you want to update."""

    description: Optional[str] = UNSET
    """The description of the distribution configuration."""

    distributions: list[Distribution]
    """The distribution settings for the configuration. Each entry defines how output images are distributed in one
    target Amazon Web Services Region. A Region can appear at most once in the list. This list replaces the
    configuration's existing distributions entirely."""

    client_token: str = Field(alias="clientToken")
    """A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you
    retry a request with the same client token, Image Builder returns the original response without running the
    operation again. For more information, see Ensuring idempotency in the Amazon EC2 API Reference."""


class UpdateDistributionConfigurationRequestDict(TypedDict):
    distribution_configuration_arn: str
    description: NotRequired[str]
    distributions: list[DistributionDict]
    client_token: str
