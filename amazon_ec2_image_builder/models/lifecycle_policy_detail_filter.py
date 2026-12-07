from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_lifecycle_policy_detail_filter import TypeLifecyclePolicyDetailFilterOrStr
from .enums.unit import UnitOrStr


class LifecyclePolicyDetailFilter(SdkBaseModel):
    type_: TypeLifecyclePolicyDetailFilterOrStr = Field(alias="type")
    """Filter resources based on either AGE or COUNT. You can only use the count filter with the DELETE action type."""

    value: int
    """The number of units for the time period or for the count. For example, a value of 6 might refer to six months or
    six AMIs. For count-based filters, this value represents the minimum number of resources to keep on hand. If you
    have fewer resources than this number, the resource is excluded from lifecycle actions."""

    unit: Optional[UnitOrStr] = UNSET
    """Defines the unit of time that the lifecycle policy uses to determine impacted resources. This is required for
    age-based rules."""

    retain_at_least: Optional[int] = Field(default=UNSET, alias="retainAtLeast")
    """For age-based filters, this is the number of resources to keep on hand after the lifecycle DELETE action is
    applied. Impacted resources are only deleted if you have more than this number of resources. If you have fewer
    resources than this number, the impacted resource is not deleted."""


class LifecyclePolicyDetailFilterDict(TypedDict):
    type_: TypeLifecyclePolicyDetailFilterOrStr
    value: int
    unit: NotRequired[UnitOrStr]
    retain_at_least: NotRequired[int]
