from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lifecycle_policy_summary import LifecyclePolicySummary, LifecyclePolicySummaryDict


class ListLifecyclePoliciesResponse(SdkBaseModel):
    lifecycle_policy_summary_list: Optional[list[LifecyclePolicySummary]] = Field(
        default=UNSET, alias="lifecyclePolicySummaryList"
    )
    """A list of lifecycle policies in your Amazon Web Services account that meet the criteria specified in the
    request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListLifecyclePoliciesResponseDict(TypedDict):
    lifecycle_policy_summary_list: NotRequired[list[LifecyclePolicySummaryDict]]
    next_token: NotRequired[str]
