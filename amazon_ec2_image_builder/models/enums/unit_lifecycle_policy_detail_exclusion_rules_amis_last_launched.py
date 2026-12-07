from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UnitLifecyclePolicyDetailExclusionRulesAmisLastLaunched(str, Enum):
    """Defines the unit of time that the lifecycle policy uses to calculate elapsed time since the last launch."""

    DAYS = "DAYS"
    WEEKS = "WEEKS"
    MONTHS = "MONTHS"
    YEARS = "YEARS"

    __str__ = str.__str__


UnitLifecyclePolicyDetailExclusionRulesAmisLastLaunchedOrStr: TypeAlias = Annotated[
    UnitLifecyclePolicyDetailExclusionRulesAmisLastLaunched | str,
    open_enum_validator(UnitLifecyclePolicyDetailExclusionRulesAmisLastLaunched),
]
