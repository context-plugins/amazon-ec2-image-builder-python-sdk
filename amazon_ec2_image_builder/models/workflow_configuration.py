from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.on_failure import OnFailureOrStr
from .workflow_parameter import WorkflowParameter, WorkflowParameterDict


class WorkflowConfiguration(SdkBaseModel):
    workflow_arn: str = Field(alias="workflowArn")
    """The Amazon Resource Name (ARN) of the workflow resource."""

    parameters: Optional[list[WorkflowParameter]] = UNSET
    """Contains parameter values for each of the parameters that the workflow document defined for the workflow
    resource."""

    parallel_group: Optional[str] = Field(default=UNSET, alias="parallelGroup")
    """Test workflows are defined within named runtime groups called parallel groups. The parallel group is the named
    group that contains this test workflow. Test workflows within a parallel group can run at the same time. Image
    Builder starts up to five test workflows in the group at the same time, and starts additional workflows as others
    complete, until all workflows in the group have completed. This field only applies for test workflows."""

    on_failure: Optional[OnFailureOrStr] = Field(default=UNSET, alias="onFailure")
    """The action to take if the workflow fails. With CONTINUE, a failed workflow is logged and image creation proceeds
    to the next workflow. If you don't set a value, the image build fails when the workflow fails. You can only set this
    property for test workflows."""


class WorkflowConfigurationDict(TypedDict):
    workflow_arn: str
    parameters: NotRequired[list[WorkflowParameterDict]]
    parallel_group: NotRequired[str]
    on_failure: NotRequired[OnFailureOrStr]
