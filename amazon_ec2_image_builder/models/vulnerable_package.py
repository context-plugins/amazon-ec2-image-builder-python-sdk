from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VulnerablePackage(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the vulnerable package."""

    version: Optional[str] = UNSET
    """The version of the vulnerable package."""

    source_layer_hash: Optional[str] = Field(default=UNSET, alias="sourceLayerHash")
    """The source layer hash of the vulnerable package."""

    epoch: Optional[int] = UNSET
    """The epoch of the vulnerable package."""

    release: Optional[str] = UNSET
    """The release of the vulnerable package."""

    arch: Optional[str] = UNSET
    """The architecture of the vulnerable package."""

    package_manager: Optional[str] = Field(default=UNSET, alias="packageManager")
    """The package manager of the vulnerable package."""

    file_path: Optional[str] = Field(default=UNSET, alias="filePath")
    """The file path of the vulnerable package."""

    fixed_in_version: Optional[str] = Field(default=UNSET, alias="fixedInVersion")
    """The version of the package that contains the vulnerability fix."""

    remediation: Optional[str] = UNSET
    """The code to run in your environment to update packages with a fix available."""


class VulnerablePackageDict(TypedDict):
    name: NotRequired[str]
    version: NotRequired[str]
    source_layer_hash: NotRequired[str]
    epoch: NotRequired[int]
    release: NotRequired[str]
    arch: NotRequired[str]
    package_manager: NotRequired[str]
    file_path: NotRequired[str]
    fixed_in_version: NotRequired[str]
    remediation: NotRequired[str]
