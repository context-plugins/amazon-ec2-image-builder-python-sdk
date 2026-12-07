from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ListImageScanFindingAggregationsRequest(SdkBaseModel):
    filter: Optional[Filter] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to specify where to start paginating. Use the nextToken value from a previously truncated response."""


class ListImageScanFindingAggregationsRequestDict(TypedDict):
    filter: NotRequired[FilterDict]
    next_token: NotRequired[str]
