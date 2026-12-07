from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImagePackage(SdkBaseModel):
    package_name: Optional[str] = Field(default=UNSET, alias="packageName")
    """The name of the package that's reported to the operating system package manager."""

    package_version: Optional[str] = Field(default=UNSET, alias="packageVersion")
    """The version of the package that's reported to the operating system package manager."""


class ImagePackageDict(TypedDict):
    package_name: NotRequired[str]
    package_version: NotRequired[str]
