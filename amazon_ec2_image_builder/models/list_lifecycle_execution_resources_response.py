from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lifecycle_execution_resource import LifecycleExecutionResource, LifecycleExecutionResourceDict
from .lifecycle_execution_state import LifecycleExecutionState, LifecycleExecutionStateDict


class ListLifecycleExecutionResourcesResponse(SdkBaseModel):
    lifecycle_execution_id: Optional[str] = Field(default=UNSET, alias="lifecycleExecutionId")
    """The unique identifier for the runtime instance of the lifecycle policy."""

    lifecycle_execution_state: Optional[LifecycleExecutionState] = Field(default=UNSET, alias="lifecycleExecutionState")
    resources: Optional[list[LifecycleExecutionResource]] = UNSET
    """A list of resources that were identified for lifecycle actions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListLifecycleExecutionResourcesResponseDict(TypedDict):
    lifecycle_execution_id: NotRequired[str]
    lifecycle_execution_state: NotRequired[LifecycleExecutionStateDict]
    resources: NotRequired[list[LifecycleExecutionResourceDict]]
    next_token: NotRequired[str]
