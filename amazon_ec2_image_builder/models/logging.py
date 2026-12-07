from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_logs import S3Logs, S3LogsDict


class Logging(SdkBaseModel):
    s3_logs: Optional[S3Logs] = Field(default=UNSET, alias="s3Logs")


class LoggingDict(TypedDict):
    s3_logs: NotRequired[S3LogsDict]
