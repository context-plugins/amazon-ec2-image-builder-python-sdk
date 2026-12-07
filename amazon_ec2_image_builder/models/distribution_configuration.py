from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .distribution import Distribution, DistributionDict


class DistributionConfiguration(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the distribution configuration."""

    name: Optional[str] = UNSET
    """The name of the distribution configuration."""

    description: Optional[str] = UNSET
    """The description of the distribution configuration."""

    distributions: Optional[list[Distribution]] = UNSET
    """The distribution objects that apply Region-specific settings for the deployment of the image to targeted
    Regions."""

    timeout_minutes: int = Field(alias="timeoutMinutes")
    """A property that Image Builder doesn't use. You can't set this property when you create or update a distribution
    configuration, and it has no effect on distribution behavior."""

    date_created: Optional[str] = Field(default=UNSET, alias="dateCreated")
    """The date on which this distribution configuration was created."""

    date_updated: Optional[str] = Field(default=UNSET, alias="dateUpdated")
    """The date on which this distribution configuration was last updated."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags of the distribution configuration."""


class DistributionConfigurationDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    distributions: NotRequired[list[DistributionDict]]
    timeout_minutes: int
    date_created: NotRequired[str]
    date_updated: NotRequired[str]
    tags: NotRequired[dict[str, str]]
