from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegisterImageOptions(SdkBaseModel):
    secure_boot_enabled: Optional[bool] = Field(default=UNSET, alias="secureBootEnabled")
    """Specifies whether Secure Boot is enabled for the output AMI. The default value is true. To disable Secure Boot
    for custom unsigned drivers, set this value to false."""

    uefi_data: Optional[str] = Field(default=UNSET, alias="uefiData")
    """A Base64-encoded representation of the non-volatile UEFI variable store. You can specify this parameter only when
    secureBootEnabled is true or unspecified. You can inspect and modify the UEFI data by using the python-uefivars tool
    on GitHub. For more information, see UEFI variables for Amazon EC2 instances."""


class RegisterImageOptionsDict(TypedDict):
    secure_boot_enabled: NotRequired[bool]
    uefi_data: NotRequired[str]
