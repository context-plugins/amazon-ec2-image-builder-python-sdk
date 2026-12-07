from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DiskImageFormat(str, Enum):
    """Export the updated image to one of the following supported disk image formats: Virtual Hard Disk (VHD) –
    Compatible with Citrix Xen and Microsoft Hyper-V virtualization products. Stream-optimized ESX Virtual Machine Disk
    (VMDK) – Compatible with VMware ESX and VMware vSphere versions 4, 5, and 6. Raw – Raw format."""

    VMDK = "VMDK"
    RAW = "RAW"
    VHD = "VHD"

    __str__ = str.__str__


DiskImageFormatOrStr: TypeAlias = Annotated[DiskImageFormat | str, open_enum_validator(DiskImageFormat)]
