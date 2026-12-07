from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartResourceStateUpdateResponse(SdkBaseModel):
    lifecycle_execution_id: Optional[str] = Field(default=UNSET, alias="lifecycleExecutionId")
    """Identifies the lifecycle execution that performs the resource state update. Image Builder only returns this field
    when it started a lifecycle execution for the update. Use it with GetLifecycleExecution to track progress."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The requested Amazon Resource Name (ARN) of the Image Builder resource for the asynchronous update."""


class StartResourceStateUpdateResponseDict(TypedDict):
    lifecycle_execution_id: NotRequired[str]
    resource_arn: NotRequired[str]
