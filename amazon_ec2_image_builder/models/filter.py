from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Filter(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the filter. Filter names are case-sensitive."""

    values: Optional[list[str]] = UNSET
    """The filter values. Filter values are case-sensitive. The name filter can use a wildcard: web* matches names that
    begin with web, and *web* matches names that contain web. The wildcard isn't supported in other positions or in
    other filters."""


class FilterDict(TypedDict):
    name: NotRequired[str]
    values: NotRequired[list[str]]
