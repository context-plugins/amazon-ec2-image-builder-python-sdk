from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_ec2_image_builder_getworkflowexecution_api import StatusEc2ImageBuilderGetworkflowexecutionApiOrStr
from .enums.type_ec2_image_builder_getworkflowexecution_api import TypeEc2ImageBuilderGetworkflowexecutionApiOrStr


class GetWorkflowExecutionResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    workflow_build_version_arn: Optional[str] = Field(default=UNSET, alias="workflowBuildVersionArn")
    """The Amazon Resource Name (ARN) of the build version for the Image Builder workflow resource that defines the
    specified runtime instance of the workflow."""

    workflow_execution_id: Optional[str] = Field(default=UNSET, alias="workflowExecutionId")
    """The unique identifier that Image Builder assigned to keep track of runtime details when it ran the workflow."""

    image_build_version_arn: Optional[str] = Field(default=UNSET, alias="imageBuildVersionArn")
    """The Amazon Resource Name (ARN) of the image build version that owns the specified runtime instance of the
    workflow."""

    type_: Optional[TypeEc2ImageBuilderGetworkflowexecutionApiOrStr] = Field(default=UNSET, alias="type")
    """The type of workflow that Image Builder ran for the specified runtime instance of the workflow."""

    status: Optional[StatusEc2ImageBuilderGetworkflowexecutionApiOrStr] = UNSET
    """The current runtime status for the specified runtime instance of the workflow. COMPLETED, FAILED,
    ROLLBACK_COMPLETED, CANCELLED, and SKIPPED are terminal states."""

    message: Optional[str] = UNSET
    """The output message from the specified runtime instance of the workflow, if applicable."""

    total_step_count: Optional[int] = Field(default=UNSET, alias="totalStepCount")
    """The total number of steps that the workflow document defines for this runtime instance of the workflow. Image
    Builder sets this count before any steps run. The sum of succeeded, skipped, and failed steps only reaches this
    total if every step finishes in one of those states."""

    total_steps_succeeded: Optional[int] = Field(default=UNSET, alias="totalStepsSucceeded")
    """A runtime count for the number of steps that ran successfully in the specified runtime instance of the
    workflow."""

    total_steps_failed: Optional[int] = Field(default=UNSET, alias="totalStepsFailed")
    """A runtime count for the number of steps that failed in the specified runtime instance of the workflow."""

    total_steps_skipped: Optional[int] = Field(default=UNSET, alias="totalStepsSkipped")
    """A runtime count for the number of steps that were skipped in the specified runtime instance of the workflow."""

    start_time: Optional[str] = Field(default=UNSET, alias="startTime")
    """The timestamp when the specified runtime instance of the workflow started."""

    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    """The timestamp when the specified runtime instance of the workflow finished."""

    parallel_group: Optional[str] = Field(default=UNSET, alias="parallelGroup")
    """The name of the parallel group that this runtime instance of the workflow ran in, if configured. Parallel groups
    apply only to test workflows."""


class GetWorkflowExecutionResponseDict(TypedDict):
    request_id: NotRequired[str]
    workflow_build_version_arn: NotRequired[str]
    workflow_execution_id: NotRequired[str]
    image_build_version_arn: NotRequired[str]
    type_: NotRequired[TypeEc2ImageBuilderGetworkflowexecutionApiOrStr]
    status: NotRequired[StatusEc2ImageBuilderGetworkflowexecutionApiOrStr]
    message: NotRequired[str]
    total_step_count: NotRequired[int]
    total_steps_succeeded: NotRequired[int]
    total_steps_failed: NotRequired[int]
    total_steps_skipped: NotRequired[int]
    start_time: NotRequired[str]
    end_time: NotRequired[str]
    parallel_group: NotRequired[str]
