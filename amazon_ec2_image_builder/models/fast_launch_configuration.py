from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fast_launch_launch_template_specification import (
    FastLaunchLaunchTemplateSpecification,
    FastLaunchLaunchTemplateSpecificationDict,
)
from .fast_launch_snapshot_configuration import FastLaunchSnapshotConfiguration, FastLaunchSnapshotConfigurationDict


class FastLaunchConfiguration(SdkBaseModel):
    enabled: bool
    """Specifies whether to enable Windows fast launch on the output AMI during distribution. A value of false means
    Image Builder takes no fast-launch action for this configuration."""

    snapshot_configuration: Optional[FastLaunchSnapshotConfiguration] = Field(
        default=UNSET, alias="snapshotConfiguration"
    )
    max_parallel_launches: Optional[int] = Field(default=UNSET, alias="maxParallelLaunches")
    """The maximum number of parallel instances that are launched for creating resources."""

    launch_template: Optional[FastLaunchLaunchTemplateSpecification] = Field(default=UNSET, alias="launchTemplate")
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The owner account ID for the fast-launch enabled Windows AMI."""


class FastLaunchConfigurationDict(TypedDict):
    enabled: bool
    snapshot_configuration: NotRequired[FastLaunchSnapshotConfigurationDict]
    max_parallel_launches: NotRequired[int]
    launch_template: NotRequired[FastLaunchLaunchTemplateSpecificationDict]
    account_id: NotRequired[str]
