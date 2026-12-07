from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_ec2_image_builder_listworkflowexecutions_api import (
    StatusEc2ImageBuilderListworkflowexecutionsApiOrStr,
)
from .enums.type_ec2_image_builder_listworkflowexecutions_api import TypeEc2ImageBuilderListworkflowexecutionsApiOrStr


class WorkflowExecutionMetadata(SdkBaseModel):
    workflow_build_version_arn: Optional[str] = Field(default=UNSET, alias="workflowBuildVersionArn")
    """The Amazon Resource Name (ARN) of the workflow resource build version that ran."""

    workflow_execution_id: Optional[str] = Field(default=UNSET, alias="workflowExecutionId")
    """Unique identifier that Image Builder assigns to keep track of runtime resources each time it runs a workflow."""

    type_: Optional[TypeEc2ImageBuilderListworkflowexecutionsApiOrStr] = Field(default=UNSET, alias="type")
    """Indicates what type of workflow that Image Builder ran for this runtime instance of the workflow."""

    status: Optional[StatusEc2ImageBuilderListworkflowexecutionsApiOrStr] = UNSET
    """The current runtime status for this workflow."""

    message: Optional[str] = UNSET
    """The runtime output message from the workflow, if applicable."""

    total_step_count: Optional[int] = Field(default=UNSET, alias="totalStepCount")
    """The total number of steps that the workflow document defines for this runtime instance of the workflow. Image
    Builder sets this count before any steps run. The sum of succeeded, skipped, and failed steps only reaches this
    total if every step finishes in one of those states."""

    total_steps_succeeded: Optional[int] = Field(default=UNSET, alias="totalStepsSucceeded")
    """A runtime count for the number of steps in the workflow that ran successfully."""

    total_steps_failed: Optional[int] = Field(default=UNSET, alias="totalStepsFailed")
    """A runtime count for the number of steps in the workflow that failed."""

    total_steps_skipped: Optional[int] = Field(default=UNSET, alias="totalStepsSkipped")
    """A runtime count for the number of steps in the workflow that were skipped."""

    start_time: Optional[str] = Field(default=UNSET, alias="startTime")
    """The timestamp when the runtime instance of this workflow started."""

    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    """The timestamp when this runtime instance of the workflow finished."""

    parallel_group: Optional[str] = Field(default=UNSET, alias="parallelGroup")
    """The name of the test group that included the test workflow resource at runtime."""

    retried: Optional[bool] = UNSET
    """Indicates whether a retry of the image build superseded this runtime instance of the workflow. When you retry a
    failed image build, Image Builder sets this flag to true on the original workflow executions that the retry
    re-ran."""


class WorkflowExecutionMetadataDict(TypedDict):
    workflow_build_version_arn: NotRequired[str]
    workflow_execution_id: NotRequired[str]
    type_: NotRequired[TypeEc2ImageBuilderListworkflowexecutionsApiOrStr]
    status: NotRequired[StatusEc2ImageBuilderListworkflowexecutionsApiOrStr]
    message: NotRequired[str]
    total_step_count: NotRequired[int]
    total_steps_succeeded: NotRequired[int]
    total_steps_failed: NotRequired[int]
    total_steps_skipped: NotRequired[int]
    start_time: NotRequired[str]
    end_time: NotRequired[str]
    parallel_group: NotRequired[str]
    retried: NotRequired[bool]
