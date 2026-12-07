from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportDiskImageResponse(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """The client token that uniquely identifies the request."""

    image_build_version_arn: Optional[str] = Field(default=UNSET, alias="imageBuildVersionArn")
    """The Amazon Resource Name (ARN) of the Image Builder image resource that this request created. The AMI doesn't
    exist yet when the response returns. The import runs asynchronously, and the output AMI appears in the image's
    output resources when the import completes."""


class ImportDiskImageResponseDict(TypedDict):
    client_token: NotRequired[str]
    image_build_version_arn: NotRequired[str]
