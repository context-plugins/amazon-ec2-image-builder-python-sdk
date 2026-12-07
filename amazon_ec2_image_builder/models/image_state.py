from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_ec2_image_builder_getimage_api import StatusEc2ImageBuilderGetimageApiOrStr
from .image_failure_context import ImageFailureContext, ImageFailureContextDict


class ImageState(SdkBaseModel):
    status: Optional[StatusEc2ImageBuilderGetimageApiOrStr] = UNSET
    """The status of the image. A new image moves through build, test, and distribution statuses during creation, and
    ends in the AVAILABLE, FAILED, or CANCELLED state. The DEPRECATED, DISABLED, and DELETED statuses come from later
    resource management actions."""

    reason: Optional[str] = UNSET
    """The reason for the status of the image."""

    failure_context: Optional[ImageFailureContext] = Field(default=UNSET, alias="failureContext")


class ImageStateDict(TypedDict):
    status: NotRequired[StatusEc2ImageBuilderGetimageApiOrStr]
    reason: NotRequired[str]
    failure_context: NotRequired[ImageFailureContextDict]
