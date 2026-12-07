from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LifecycleExecutionResourcesImpactedSummary(SdkBaseModel):
    has_impacted_resources: Optional[bool] = Field(default=UNSET, alias="hasImpactedResources")
    """Indicates whether the lifecycle execution identified any resources to take lifecycle actions on."""


class LifecycleExecutionResourcesImpactedSummaryDict(TypedDict):
    has_impacted_resources: NotRequired[bool]
