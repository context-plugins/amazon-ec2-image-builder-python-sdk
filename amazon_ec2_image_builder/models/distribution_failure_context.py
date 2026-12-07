from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .region_failure import RegionFailure, RegionFailureDict


class DistributionFailureContext(SdkBaseModel):
    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The error message for the distribution failure."""

    region_failures: Optional[list[RegionFailure]] = Field(default=UNSET, alias="regionFailures")
    """The details about the failure for each Region where the image didn't finish distribution or configuration."""


class DistributionFailureContextDict(TypedDict):
    error_message: NotRequired[str]
    region_failures: NotRequired[list[RegionFailureDict]]
