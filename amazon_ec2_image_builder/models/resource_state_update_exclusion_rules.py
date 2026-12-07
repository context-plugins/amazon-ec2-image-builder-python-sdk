from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lifecycle_policy_detail_exclusion_rules_amis import (
    LifecyclePolicyDetailExclusionRulesAmis,
    LifecyclePolicyDetailExclusionRulesAmisDict,
)


class ResourceStateUpdateExclusionRules(SdkBaseModel):
    amis: Optional[LifecyclePolicyDetailExclusionRulesAmis] = UNSET


class ResourceStateUpdateExclusionRulesDict(TypedDict):
    amis: NotRequired[LifecyclePolicyDetailExclusionRulesAmisDict]
