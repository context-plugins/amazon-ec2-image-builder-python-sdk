from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LatestVersionReferences(SdkBaseModel):
    latest_version_arn: Optional[str] = Field(default=UNSET, alias="latestVersionArn")
    """The latest version Amazon Resource Name (ARN) of the Image Builder resource."""

    latest_major_version_arn: Optional[str] = Field(default=UNSET, alias="latestMajorVersionArn")
    """The latest version Amazon Resource Name (ARN) with the same major version of the Image Builder resource."""

    latest_minor_version_arn: Optional[str] = Field(default=UNSET, alias="latestMinorVersionArn")
    """The latest version Amazon Resource Name (ARN) with the same minor version of the Image Builder resource."""

    latest_patch_version_arn: Optional[str] = Field(default=UNSET, alias="latestPatchVersionArn")
    """The latest version Amazon Resource Name (ARN) with the same patch version of the Image Builder resource."""


class LatestVersionReferencesDict(TypedDict):
    latest_version_arn: NotRequired[str]
    latest_major_version_arn: NotRequired[str]
    latest_minor_version_arn: NotRequired[str]
    latest_patch_version_arn: NotRequired[str]
