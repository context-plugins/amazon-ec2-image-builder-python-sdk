from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lifecycle_policy_detail_action import LifecyclePolicyDetailAction, LifecyclePolicyDetailActionDict
from .lifecycle_policy_detail_exclusion_rules import (
    LifecyclePolicyDetailExclusionRules,
    LifecyclePolicyDetailExclusionRulesDict,
)
from .lifecycle_policy_detail_filter import LifecyclePolicyDetailFilter, LifecyclePolicyDetailFilterDict


class LifecyclePolicyDetail(SdkBaseModel):
    action: LifecyclePolicyDetailAction
    filter: LifecyclePolicyDetailFilter
    exclusion_rules: Optional[LifecyclePolicyDetailExclusionRules] = Field(default=UNSET, alias="exclusionRules")


class LifecyclePolicyDetailDict(TypedDict):
    action: LifecyclePolicyDetailActionDict
    filter: LifecyclePolicyDetailFilterDict
    exclusion_rules: NotRequired[LifecyclePolicyDetailExclusionRulesDict]
