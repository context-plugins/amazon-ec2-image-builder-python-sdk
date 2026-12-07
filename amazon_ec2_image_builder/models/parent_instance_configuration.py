from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .auto_scaling_group_configuration import AutoScalingGroupConfiguration, AutoScalingGroupConfigurationDict


class ParentInstanceConfiguration(SdkBaseModel):
    auto_scaling_group: AutoScalingGroupConfiguration = Field(alias="autoScalingGroup")


class ParentInstanceConfigurationDict(TypedDict):
    auto_scaling_group: AutoScalingGroupConfigurationDict
