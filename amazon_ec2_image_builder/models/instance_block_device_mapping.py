from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ebs_instance_block_device_specification import (
    EbsInstanceBlockDeviceSpecification,
    EbsInstanceBlockDeviceSpecificationDict,
)


class InstanceBlockDeviceMapping(SdkBaseModel):
    device_name: Optional[str] = Field(default=UNSET, alias="deviceName")
    """The device to which these mappings apply."""

    ebs: Optional[EbsInstanceBlockDeviceSpecification] = UNSET
    virtual_name: Optional[str] = Field(default=UNSET, alias="virtualName")
    """The virtual device name for instance ephemeral devices."""

    no_device: Optional[str] = Field(default=UNSET, alias="noDevice")
    """Specifies a mapping to remove from the base image."""


class InstanceBlockDeviceMappingDict(TypedDict):
    device_name: NotRequired[str]
    ebs: NotRequired[EbsInstanceBlockDeviceSpecificationDict]
    virtual_name: NotRequired[str]
    no_device: NotRequired[str]
