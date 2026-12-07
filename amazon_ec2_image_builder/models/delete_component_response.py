from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteComponentResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    component_build_version_arn: Optional[str] = Field(default=UNSET, alias="componentBuildVersionArn")
    """The Amazon Resource Name (ARN) of the component build version that this request deleted."""


class DeleteComponentResponseDict(TypedDict):
    request_id: NotRequired[str]
    component_build_version_arn: NotRequired[str]
