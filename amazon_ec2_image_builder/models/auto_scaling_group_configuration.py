from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AutoScalingGroupConfiguration(SdkBaseModel):
    name: str
    """The name of the Auto Scaling group, in the same account and Amazon Web Services Region as the infrastructure
    configuration. To specify a group, you must have permissions to describe it."""

    capacity_wait_timeout_seconds: Optional[int] = Field(default=UNSET, alias="capacityWaitTimeoutSeconds")
    """The number of seconds that Image Builder waits for an instance to become available in the group before the build
    fails. If you set this value to 0 or omit it, the build fails as soon as the group has no instance available."""


class AutoScalingGroupConfigurationDict(TypedDict):
    name: str
    capacity_wait_timeout_seconds: NotRequired[int]
