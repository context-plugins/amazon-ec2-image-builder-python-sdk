from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.disk_image_format import DiskImageFormatOrStr


class S3ExportConfiguration(SdkBaseModel):
    role_name: str = Field(alias="roleName")
    """The name of the role that grants VM Import/Export permission to export images to your S3 bucket."""

    disk_image_format: DiskImageFormatOrStr = Field(alias="diskImageFormat")
    """Export the updated image to one of the following supported disk image formats: Virtual Hard Disk (VHD) –
    Compatible with Citrix Xen and Microsoft Hyper-V virtualization products. Stream-optimized ESX Virtual Machine Disk
    (VMDK) – Compatible with VMware ESX and VMware vSphere versions 4, 5, and 6. Raw – Raw format."""

    s3_bucket: str = Field(alias="s3Bucket")
    """The S3 bucket in which to store the output disk images for your VM."""

    s3_prefix: Optional[str] = Field(default=UNSET, alias="s3Prefix")
    """The Amazon S3 path for the bucket where the output disk images for your VM are stored."""


class S3ExportConfigurationDict(TypedDict):
    role_name: str
    disk_image_format: DiskImageFormatOrStr
    s3_bucket: str
    s3_prefix: NotRequired[str]
