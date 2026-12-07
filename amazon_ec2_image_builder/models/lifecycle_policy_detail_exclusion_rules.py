from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lifecycle_policy_detail_exclusion_rules_amis import (
    LifecyclePolicyDetailExclusionRulesAmis,
    LifecyclePolicyDetailExclusionRulesAmisDict,
)


class LifecyclePolicyDetailExclusionRules(SdkBaseModel):
    tag_map: Optional[dict[str, str]] = Field(default=UNSET, alias="tagMap")
    """Contains a list of tags that Image Builder uses to skip lifecycle actions for Image Builder image resources that
    have them."""

    amis: Optional[LifecyclePolicyDetailExclusionRulesAmis] = UNSET


class LifecyclePolicyDetailExclusionRulesDict(TypedDict):
    tag_map: NotRequired[dict[str, str]]
    amis: NotRequired[LifecyclePolicyDetailExclusionRulesAmisDict]
