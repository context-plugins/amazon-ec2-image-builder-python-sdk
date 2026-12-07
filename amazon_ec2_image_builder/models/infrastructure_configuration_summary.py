from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .placement import Placement, PlacementDict


class InfrastructureConfigurationSummary(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the infrastructure configuration."""

    name: Optional[str] = UNSET
    """The name of the infrastructure configuration."""

    description: Optional[str] = UNSET
    """The description of the infrastructure configuration."""

    date_created: Optional[str] = Field(default=UNSET, alias="dateCreated")
    """The date on which the infrastructure configuration was created."""

    date_updated: Optional[str] = Field(default=UNSET, alias="dateUpdated")
    """The date on which the infrastructure configuration was last updated."""

    resource_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="resourceTags")
    """The metadata tags assigned to the Amazon EC2 build and test instances that Image Builder launches during image
    creation."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags of the infrastructure configuration."""

    instance_types: Optional[list[str]] = Field(default=UNSET, alias="instanceTypes")
    """The instance types of the infrastructure configuration."""

    instance_profile_name: Optional[str] = Field(default=UNSET, alias="instanceProfileName")
    """The instance profile of the infrastructure configuration."""

    placement: Optional[Placement] = UNSET


class InfrastructureConfigurationSummaryDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    date_created: NotRequired[str]
    date_updated: NotRequired[str]
    resource_tags: NotRequired[dict[str, str]]
    tags: NotRequired[dict[str, str]]
    instance_types: NotRequired[list[str]]
    instance_profile_name: NotRequired[str]
    placement: NotRequired[PlacementDict]
