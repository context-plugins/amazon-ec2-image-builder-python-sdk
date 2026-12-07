from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.unit_lifecycle_policy_detail_exclusion_rules_amis_last_launched import (
    UnitLifecyclePolicyDetailExclusionRulesAmisLastLaunchedOrStr,
)


class LifecyclePolicyDetailExclusionRulesAmisLastLaunched(SdkBaseModel):
    value: int
    """The integer number of units for the time period. For example 6 (months)."""

    unit: UnitLifecyclePolicyDetailExclusionRulesAmisLastLaunchedOrStr
    """Defines the unit of time that the lifecycle policy uses to calculate elapsed time since the last launch."""


class LifecyclePolicyDetailExclusionRulesAmisLastLaunchedDict(TypedDict):
    value: int
    unit: UnitLifecyclePolicyDetailExclusionRulesAmisLastLaunchedOrStr
