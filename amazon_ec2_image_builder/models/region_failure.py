from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.image_configuration_step import ImageConfigurationStepOrStr
from .enums.status_region_failure import StatusRegionFailureOrStr


class RegionFailure(SdkBaseModel):
    region: Optional[str] = UNSET
    """The Region where the failure occurred."""

    status: Optional[StatusRegionFailureOrStr] = UNSET
    """The failure status for the Region. Indicates whether the process failed, was canceled, or timed out."""

    image_configuration_step: Optional[ImageConfigurationStepOrStr] = Field(
        default=UNSET, alias="imageConfigurationStep"
    )
    """The image configuration step where the failure occurred. Image Builder sets this property when the failure
    happened during post-distribution configuration, such as launch template updates or virtual machine (VM) export.
    This property doesn't appear for failures that occurred while Image Builder copied the image to the Region."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The error message for the failure in the Region."""

    target_account_id: Optional[str] = Field(default=UNSET, alias="targetAccountId")
    """The account ID of the account that the image was distributed to in the Region."""


class RegionFailureDict(TypedDict):
    region: NotRequired[str]
    status: NotRequired[StatusRegionFailureOrStr]
    image_configuration_step: NotRequired[ImageConfigurationStepOrStr]
    error_message: NotRequired[str]
    target_account_id: NotRequired[str]
