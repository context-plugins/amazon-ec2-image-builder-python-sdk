from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImageLoggingConfiguration(SdkBaseModel):
    log_group_name: Optional[str] = Field(default=UNSET, alias="logGroupName")
    """The log group name that Image Builder uses for image creation. If not specified, the log group name defaults to
    /aws/imagebuilder/image-name."""


class ImageLoggingConfigurationDict(TypedDict):
    log_group_name: NotRequired[str]
