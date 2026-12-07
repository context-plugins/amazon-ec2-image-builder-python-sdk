from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Logs(SdkBaseModel):
    s3_bucket_name: Optional[str] = Field(default=UNSET, alias="s3BucketName")
    """The name of an existing Amazon S3 bucket where Image Builder saves build logs. The bucket isn't validated when
    you create or update the configuration, and Image Builder doesn't create it. The instance profile associated with
    this infrastructure configuration must have permission to write to the bucket."""

    s3_key_prefix: Optional[str] = Field(default=UNSET, alias="s3KeyPrefix")
    """The Amazon S3 key prefix under which Image Builder writes build and test logs in the bucket."""


class S3LogsDict(TypedDict):
    s3_bucket_name: NotRequired[str]
    s3_key_prefix: NotRequired[str]
