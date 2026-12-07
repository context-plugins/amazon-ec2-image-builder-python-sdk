from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .lifecycle_execution_resources_impacted_summary import (
    LifecycleExecutionResourcesImpactedSummary,
    LifecycleExecutionResourcesImpactedSummaryDict,
)
from .lifecycle_execution_state import LifecycleExecutionState, LifecycleExecutionStateDict


class LifecycleExecution(SdkBaseModel):
    lifecycle_execution_id: Optional[str] = Field(default=UNSET, alias="lifecycleExecutionId")
    """Identifies the lifecycle policy runtime instance."""

    lifecycle_policy_arn: Optional[str] = Field(default=UNSET, alias="lifecyclePolicyArn")
    """The Amazon Resource Name (ARN) of the lifecycle policy that ran."""

    resources_impacted_summary: Optional[LifecycleExecutionResourcesImpactedSummary] = Field(
        default=UNSET, alias="resourcesImpactedSummary"
    )
    state: Optional[LifecycleExecutionState] = UNSET
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The timestamp when the lifecycle runtime instance started."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The timestamp when the lifecycle runtime instance completed."""


class LifecycleExecutionDict(TypedDict):
    lifecycle_execution_id: NotRequired[str]
    lifecycle_policy_arn: NotRequired[str]
    resources_impacted_summary: NotRequired[LifecycleExecutionResourcesImpactedSummaryDict]
    state: NotRequired[LifecycleExecutionStateDict]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
