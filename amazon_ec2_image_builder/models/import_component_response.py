from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportComponentResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The client token that uniquely identifies the request."""

    component_build_version_arn: Optional[str] = Field(default=UNSET, alias="componentBuildVersionArn")
    """The Amazon Resource Name (ARN) of the imported component."""


class ImportComponentResponseDict(TypedDict):
    request_id: NotRequired[str]
    client_token: NotRequired[str]
    component_build_version_arn: NotRequired[str]
