from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rollback_status import RollbackStatusOrStr
from .enums.status_ec2_image_builder_getworkflowstepexecution_api import (
    StatusEc2ImageBuilderGetworkflowstepexecutionApiOrStr,
)


class GetWorkflowStepExecutionResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    step_execution_id: Optional[str] = Field(default=UNSET, alias="stepExecutionId")
    """The unique identifier for the runtime instance of the workflow step that you specified in the request."""

    workflow_build_version_arn: Optional[str] = Field(default=UNSET, alias="workflowBuildVersionArn")
    """The Amazon Resource Name (ARN) of the build version for the Image Builder workflow resource that defines this
    workflow step."""

    workflow_execution_id: Optional[str] = Field(default=UNSET, alias="workflowExecutionId")
    """The unique identifier that Image Builder assigned to keep track of runtime details when it ran the workflow."""

    image_build_version_arn: Optional[str] = Field(default=UNSET, alias="imageBuildVersionArn")
    """The Amazon Resource Name (ARN) of the image build version that owns the specified runtime instance of the
    workflow step."""

    name: Optional[str] = UNSET
    """The name of the specified runtime instance of the workflow step."""

    description: Optional[str] = UNSET
    """Describes the specified workflow step."""

    action: Optional[str] = UNSET
    """The name of the action that the specified step performs."""

    status: Optional[StatusEc2ImageBuilderGetworkflowstepexecutionApiOrStr] = UNSET
    """The current status for the specified runtime instance of the workflow step."""

    rollback_status: Optional[RollbackStatusOrStr] = Field(default=UNSET, alias="rollbackStatus")
    """Reports on the rollback status of the specified runtime instance of the workflow step, if applicable. Rollback
    runs when the workflow execution fails, and undoes the work that completed steps performed."""

    message: Optional[str] = UNSET
    """The output message from the specified runtime instance of the workflow step, if applicable."""

    inputs: Optional[str] = UNSET
    """Input parameters that Image Builder provided for the specified runtime instance of the workflow step, as a
    JSON-encoded string."""

    outputs: Optional[str] = UNSET
    """The output values that the specified runtime instance of the workflow step produced, as a JSON-encoded string.
    For example, a step that launches an instance outputs the instance ID. If the step failed, this field contains the
    error message."""

    start_time: Optional[str] = Field(default=UNSET, alias="startTime")
    """The timestamp when the specified runtime instance of the workflow step started."""

    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    """The timestamp when the specified runtime instance of the workflow step finished."""

    on_failure: Optional[str] = Field(default=UNSET, alias="onFailure")
    """The action that the workflow takes if this step fails, as configured in the workflow document. Abort fails the
    workflow and rolls back completed steps. Continue proceeds to the next step. If the step doesn't set a value, it
    defaults to Abort."""

    timeout_seconds: Optional[int] = Field(default=UNSET, alias="timeoutSeconds")
    """The maximum duration in seconds for this step to complete its action. If the workflow document doesn't set a
    timeout for the step, Image Builder applies the default timeout for the step's action. This field returns that
    value."""

    attempt_number: Optional[int] = Field(default=UNSET, alias="attemptNumber")
    """The current attempt number for the specified runtime instance of the workflow step. The first run is attempt one.
    The number increases by one for each retry."""

    max_attempts: Optional[int] = Field(default=UNSET, alias="maxAttempts")
    """The maximum number of attempts allowed for the specified runtime instance of the workflow step, based on the
    retry configuration in the workflow document. If the step doesn't configure retries, the maximum is one attempt."""


class GetWorkflowStepExecutionResponseDict(TypedDict):
    request_id: NotRequired[str]
    step_execution_id: NotRequired[str]
    workflow_build_version_arn: NotRequired[str]
    workflow_execution_id: NotRequired[str]
    image_build_version_arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    action: NotRequired[str]
    status: NotRequired[StatusEc2ImageBuilderGetworkflowstepexecutionApiOrStr]
    rollback_status: NotRequired[RollbackStatusOrStr]
    message: NotRequired[str]
    inputs: NotRequired[str]
    outputs: NotRequired[str]
    start_time: NotRequired[str]
    end_time: NotRequired[str]
    on_failure: NotRequired[str]
    timeout_seconds: NotRequired[int]
    attempt_number: NotRequired[int]
    max_attempts: NotRequired[int]
