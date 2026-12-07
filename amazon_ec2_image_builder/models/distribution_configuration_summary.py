from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DistributionConfigurationSummary(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the distribution configuration."""

    name: Optional[str] = UNSET
    """The name of the distribution configuration."""

    description: Optional[str] = UNSET
    """The description of the distribution configuration."""

    date_created: Optional[str] = Field(default=UNSET, alias="dateCreated")
    """The date on which the distribution configuration was created."""

    date_updated: Optional[str] = Field(default=UNSET, alias="dateUpdated")
    """The date on which the distribution configuration was updated."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags associated with the distribution configuration."""

    regions: Optional[list[str]] = UNSET
    """A list of the Regions that the distribution configuration distributes images to."""


class DistributionConfigurationSummaryDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    date_created: NotRequired[str]
    date_updated: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    regions: NotRequired[list[str]]
