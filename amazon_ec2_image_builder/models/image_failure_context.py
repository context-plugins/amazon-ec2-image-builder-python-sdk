from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .component_failure_context import ComponentFailureContext, ComponentFailureContextDict
from .distribution_failure_context import DistributionFailureContext, DistributionFailureContextDict
from .enums.image_status import ImageStatusOrStr


class ImageFailureContext(SdkBaseModel):
    image_status: Optional[ImageStatusOrStr] = Field(default=UNSET, alias="imageStatus")
    """The status that the image had when the failure occurred. This indicates the stage of the image creation process
    where the image failed, for example BUILDING or DISTRIBUTING."""

    workflow_execution_id: Optional[str] = Field(default=UNSET, alias="workflowExecutionId")
    """The unique identifier of the workflow execution that was running when the image failed."""

    workflow_arn: Optional[str] = Field(default=UNSET, alias="workflowArn")
    """The Amazon Resource Name (ARN) of the workflow build version that was running when the image failed."""

    step_execution_id: Optional[str] = Field(default=UNSET, alias="stepExecutionId")
    """The unique identifier of the workflow step execution that failed."""

    failed_step: Optional[str] = Field(default=UNSET, alias="failedStep")
    """The name of the workflow step that failed, as it appears in the workflow document."""

    component_failure: Optional[ComponentFailureContext] = Field(default=UNSET, alias="componentFailure")
    distribution_failure: Optional[DistributionFailureContext] = Field(default=UNSET, alias="distributionFailure")


class ImageFailureContextDict(TypedDict):
    image_status: NotRequired[ImageStatusOrStr]
    workflow_execution_id: NotRequired[str]
    workflow_arn: NotRequired[str]
    step_execution_id: NotRequired[str]
    failed_step: NotRequired[str]
    component_failure: NotRequired[ComponentFailureContextDict]
    distribution_failure: NotRequired[DistributionFailureContextDict]
