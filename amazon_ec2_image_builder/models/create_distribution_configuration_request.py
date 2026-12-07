from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .distribution import Distribution, DistributionDict


class CreateDistributionConfigurationRequest(SdkBaseModel):
    name: str
    """The name of the distribution configuration. Distribution configuration names must be unique to your account in
    each Amazon Web Services Region. Image Builder generates the distribution configuration ARN from a normalized form
    of the name, so names that differ only in case, spaces, or underscores count as the same name."""

    description: Optional[str] = UNSET
    """The description of the distribution configuration."""

    distributions: list[Distribution]
    """The distribution settings for the configuration. Each entry defines how output images are distributed in one
    target Amazon Web Services Region. A Region can appear at most once in the list."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags of the distribution configuration."""

    client_token: str = Field(alias="clientToken")
    """A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you
    retry a request with the same client token, Image Builder returns the original response without running the
    operation again. For more information, see Ensuring idempotency in the Amazon EC2 API Reference."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="dryRun")
    """Validates the required permissions and request parameters without performing the operation. If validation
    succeeds, the operation returns a DryRunOperationException error response."""


class CreateDistributionConfigurationRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    distributions: list[DistributionDict]
    tags: NotRequired[dict[str, str]]
    client_token: str
    dry_run: NotRequired[bool]
