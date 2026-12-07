from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PipelineLoggingConfiguration(SdkBaseModel):
    image_log_group_name: Optional[str] = Field(default=UNSET, alias="imageLogGroupName")
    """Specifies the CloudWatch Logs log group name for image build logs. The log group name can contain alphanumeric
    characters, hyphens, underscores, forward slashes, and periods, up to 512 characters. Log group names not starting
    with /aws/imagebuilder/ require an executionRole with CloudWatch Logs write permissions. If not specified, defaults
    to /aws/imagebuilder/image-name."""

    pipeline_log_group_name: Optional[str] = Field(default=UNSET, alias="pipelineLogGroupName")
    """Specifies the CloudWatch Logs log group name for pipeline execution logs. The log group name can contain
    alphanumeric characters, hyphens, underscores, forward slashes, and periods, up to 512 characters. Log group names
    not starting with /aws/imagebuilder/ require an executionRole with CloudWatch Logs write permissions. If not
    specified, defaults to /aws/imagebuilder/pipeline/pipeline-name."""


class PipelineLoggingConfigurationDict(TypedDict):
    image_log_group_name: NotRequired[str]
    pipeline_log_group_name: NotRequired[str]
