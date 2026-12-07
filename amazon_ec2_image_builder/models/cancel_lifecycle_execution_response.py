from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CancelLifecycleExecutionResponse(SdkBaseModel):
    lifecycle_execution_id: Optional[str] = Field(default=UNSET, alias="lifecycleExecutionId")
    """The unique identifier of the lifecycle execution that the cancellation request applies to. The cancellation
    completes asynchronously."""


class CancelLifecycleExecutionResponseDict(TypedDict):
    lifecycle_execution_id: NotRequired[str]
