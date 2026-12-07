from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lifecycle_execution import LifecycleExecution, LifecycleExecutionDict


class ListLifecycleExecutionsResponse(SdkBaseModel):
    lifecycle_executions: Optional[list[LifecycleExecution]] = Field(default=UNSET, alias="lifecycleExecutions")
    """A list of lifecycle runtime instances for the specified resource."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListLifecycleExecutionsResponseDict(TypedDict):
    lifecycle_executions: NotRequired[list[LifecycleExecutionDict]]
    next_token: NotRequired[str]
