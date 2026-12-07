from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.volume_type import VolumeTypeOrStr


class EbsInstanceBlockDeviceSpecification(SdkBaseModel):
    encrypted: Optional[bool] = UNSET
    """Specifies whether to encrypt the device."""

    delete_on_termination: Optional[bool] = Field(default=UNSET, alias="deleteOnTermination")
    """Specifies whether to delete the associated device on termination."""

    iops: Optional[int] = UNSET
    """The IOPS value for the device. Required only when volumeType is io1 or io2."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The Amazon Resource Name (ARN) that uniquely identifies the KMS key to use when encrypting the device. This can
    be either the Key ARN or the Alias ARN. For more information, see Key identifiers (KeyId) in the Key Management
    Service Developer Guide."""

    snapshot_id: Optional[str] = Field(default=UNSET, alias="snapshotId")
    """The snapshot that defines the device contents."""

    volume_size: Optional[int] = Field(default=UNSET, alias="volumeSize")
    """Overrides the volume size for the device."""

    volume_type: Optional[VolumeTypeOrStr] = Field(default=UNSET, alias="volumeType")
    """Overrides the volume type for the device."""

    throughput: Optional[int] = UNSET
    """For GP3 volumes only – The throughput in MiB/s that the volume supports."""


class EbsInstanceBlockDeviceSpecificationDict(TypedDict):
    encrypted: NotRequired[bool]
    delete_on_termination: NotRequired[bool]
    iops: NotRequired[int]
    kms_key_id: NotRequired[str]
    snapshot_id: NotRequired[str]
    volume_size: NotRequired[int]
    volume_type: NotRequired[VolumeTypeOrStr]
    throughput: NotRequired[int]
