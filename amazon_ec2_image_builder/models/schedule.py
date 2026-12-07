from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_disable_policy import AutoDisablePolicy, AutoDisablePolicyDict
from .enums.pipeline_execution_start_condition import PipelineExecutionStartConditionOrStr


class Schedule(SdkBaseModel):
    schedule_expression: Optional[str] = Field(default=UNSET, alias="scheduleExpression")
    """The expression determines how often EC2 Image Builder evaluates your pipelineExecutionStartCondition. You can
    specify a cron expression, or a rate expression such as rate(1 day). For information on how to format a cron
    expression in Image Builder, see Use cron expressions in EC2 Image Builder."""

    timezone: Optional[str] = UNSET
    """The timezone that applies to the scheduling expression. Specify a value in IANA timezone format, for example
    Etc/UTC or America/Los_Angeles. If not specified, this defaults to UTC."""

    pipeline_execution_start_condition: Optional[PipelineExecutionStartConditionOrStr] = Field(
        default=UNSET, alias="pipelineExecutionStartCondition"
    )
    """The start condition configures when the pipeline should trigger a new image build, as follows. If no value is set
    Image Builder defaults to EXPRESSION_MATCH_AND_DEPENDENCY_UPDATES_AVAILABLE.
    EXPRESSION_MATCH_AND_DEPENDENCY_UPDATES_AVAILABLE (default) – When you use semantic version filters on the base
    image or components in your image recipe, EC2 Image Builder builds a new image only when there are new versions of
    the base image or components in your recipe that match the filter. For semantic version syntax, see CreateComponent.
    EXPRESSION_MATCH_ONLY – This condition builds a new image every t"""

    auto_disable_policy: Optional[AutoDisablePolicy] = Field(default=UNSET, alias="autoDisablePolicy")


class ScheduleDict(TypedDict):
    schedule_expression: NotRequired[str]
    timezone: NotRequired[str]
    pipeline_execution_start_condition: NotRequired[PipelineExecutionStartConditionOrStr]
    auto_disable_policy: NotRequired[AutoDisablePolicyDict]
