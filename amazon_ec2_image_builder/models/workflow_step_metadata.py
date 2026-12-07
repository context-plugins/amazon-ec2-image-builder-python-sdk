from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rollback_status_ec2_image_builder_listworkflowstepexecutions_api import (
    RollbackStatusEc2ImageBuilderListworkflowstepexecutionsApiOrStr,
)
from .enums.status_ec2_image_builder_listworkflowstepexecutions_api import (
    StatusEc2ImageBuilderListworkflowstepexecutionsApiOrStr,
)


class WorkflowStepMetadata(SdkBaseModel):
    step_execution_id: Optional[str] = Field(default=UNSET, alias="stepExecutionId")
    """A unique identifier for the workflow step, assigned at runtime."""

    name: Optional[str] = UNSET
    """The name of the workflow step."""

    description: Optional[str] = UNSET
    """Description of the workflow step."""

    action: Optional[str] = UNSET
    """The step action name."""

    status: Optional[StatusEc2ImageBuilderListworkflowstepexecutionsApiOrStr] = UNSET
    """Runtime status for the workflow step."""

    rollback_status: Optional[RollbackStatusEc2ImageBuilderListworkflowstepexecutionsApiOrStr] = Field(
        default=UNSET, alias="rollbackStatus"
    )
    """Reports on the rollback status of the step, if applicable."""

    message: Optional[str] = UNSET
    """Detailed output message that the workflow step provides at runtime."""

    inputs: Optional[str] = UNSET
    """Input parameters that Image Builder provides for the workflow step, as a JSON-encoded string."""

    outputs: Optional[str] = UNSET
    """The output values that the workflow step produced for this runtime instance of the workflow, as a JSON-encoded
    string. For example, a step that launches an instance outputs the instance ID. If the step failed, this field
    contains the error message."""

    start_time: Optional[str] = Field(default=UNSET, alias="startTime")
    """The timestamp when the workflow step started."""

    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    """The timestamp when the workflow step finished."""

    attempt_number: Optional[int] = Field(default=UNSET, alias="attemptNumber")
    """The current attempt number for the workflow step. The first run is attempt one. The number increases by one for
    each retry."""

    max_attempts: Optional[int] = Field(default=UNSET, alias="maxAttempts")
    """The maximum number of attempts allowed for the workflow step, based on the retry configuration in the workflow
    document. If the step doesn't configure retries, the maximum is one attempt."""


class WorkflowStepMetadataDict(TypedDict):
    step_execution_id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    action: NotRequired[str]
    status: NotRequired[StatusEc2ImageBuilderListworkflowstepexecutionsApiOrStr]
    rollback_status: NotRequired[RollbackStatusEc2ImageBuilderListworkflowstepexecutionsApiOrStr]
    message: NotRequired[str]
    inputs: NotRequired[str]
    outputs: NotRequired[str]
    start_time: NotRequired[str]
    end_time: NotRequired[str]
    attempt_number: NotRequired[int]
    max_attempts: NotRequired[int]
