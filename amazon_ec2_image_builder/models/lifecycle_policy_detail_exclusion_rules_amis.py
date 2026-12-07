from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lifecycle_policy_detail_exclusion_rules_amis_last_launched import (
    LifecyclePolicyDetailExclusionRulesAmisLastLaunched,
    LifecyclePolicyDetailExclusionRulesAmisLastLaunchedDict,
)


class LifecyclePolicyDetailExclusionRulesAmis(SdkBaseModel):
    is_public: Optional[bool] = Field(default=UNSET, alias="isPublic")
    """Configures whether public AMIs are excluded from the lifecycle action."""

    regions: Optional[list[str]] = UNSET
    """Configures Amazon Web Services Regions that are excluded from the lifecycle action."""

    shared_accounts: Optional[list[str]] = Field(default=UNSET, alias="sharedAccounts")
    """The lifecycle action doesn't apply to AMIs that are shared with any of the specified Amazon Web Services
    accounts."""

    last_launched: Optional[LifecyclePolicyDetailExclusionRulesAmisLastLaunched] = Field(
        default=UNSET, alias="lastLaunched"
    )
    tag_map: Optional[dict[str, str]] = Field(default=UNSET, alias="tagMap")
    """Lifecycle actions don't apply to AMIs that have any of these tags. Both the key and the value must match."""


class LifecyclePolicyDetailExclusionRulesAmisDict(TypedDict):
    is_public: NotRequired[bool]
    regions: NotRequired[list[str]]
    shared_accounts: NotRequired[list[str]]
    last_launched: NotRequired[LifecyclePolicyDetailExclusionRulesAmisLastLaunchedDict]
    tag_map: NotRequired[dict[str, str]]
