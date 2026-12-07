from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .workflow_step_execution import WorkflowStepExecution, WorkflowStepExecutionDict


class ListWaitingWorkflowStepsResponse(SdkBaseModel):
    steps: Optional[list[WorkflowStepExecution]] = UNSET
    """An array of the workflow steps that are waiting for action in your Amazon Web Services account. Each step is
    paused at a WaitForAction step, and remains in the list until you respond with SendWorkflowStepAction or the wait
    times out."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListWaitingWorkflowStepsResponseDict(TypedDict):
    steps: NotRequired[list[WorkflowStepExecutionDict]]
    next_token: NotRequired[str]
