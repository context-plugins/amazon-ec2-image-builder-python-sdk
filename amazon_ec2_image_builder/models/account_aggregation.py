from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .severity_counts import SeverityCounts, SeverityCountsDict


class AccountAggregation(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """Identifies the account that owns the aggregated resource findings."""

    severity_counts: Optional[SeverityCounts] = Field(default=UNSET, alias="severityCounts")


class AccountAggregationDict(TypedDict):
    account_id: NotRequired[str]
    severity_counts: NotRequired[SeverityCountsDict]
