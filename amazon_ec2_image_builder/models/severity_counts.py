from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SeverityCounts(SdkBaseModel):
    all: Optional[int] = UNSET
    """The total number of findings across all severity levels for the specified filter."""

    critical: Optional[int] = UNSET
    """The number of critical severity findings for the specified filter."""

    high: Optional[int] = UNSET
    """The number of high severity findings for the specified filter."""

    medium: Optional[int] = UNSET
    """The number of medium severity findings for the specified filter."""


class SeverityCountsDict(TypedDict):
    all: NotRequired[int]
    critical: NotRequired[int]
    high: NotRequired[int]
    medium: NotRequired[int]
