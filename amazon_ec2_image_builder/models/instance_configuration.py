from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_block_device_mapping import InstanceBlockDeviceMapping, InstanceBlockDeviceMappingDict


class InstanceConfiguration(SdkBaseModel):
    image: Optional[str] = UNSET
    """The base image for a container build and test instance. This can contain an AMI ID or it can specify an Amazon
    Web Services Systems Manager (SSM) Parameter Store Parameter, prefixed by ssm:, followed by the parameter name or
    ARN. If not specified, Image Builder uses the appropriate ECS-optimized AMI as a base image."""

    block_device_mappings: Optional[list[InstanceBlockDeviceMapping]] = Field(
        default=UNSET, alias="blockDeviceMappings"
    )
    """Defines the block device mappings for the EC2 instance that Image Builder launches to build and test your
    container image."""


class InstanceConfigurationDict(TypedDict):
    image: NotRequired[str]
    block_device_mappings: NotRequired[list[InstanceBlockDeviceMappingDict]]
