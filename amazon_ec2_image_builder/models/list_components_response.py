from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .component_version import ComponentVersion, ComponentVersionDict


class ListComponentsResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    component_version_list: Optional[list[ComponentVersion]] = Field(default=UNSET, alias="componentVersionList")
    """The list of component semantic versions. The semantic version has four nodes: ../. You can assign values for the
    first three, and can filter on all of them."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListComponentsResponseDict(TypedDict):
    request_id: NotRequired[str]
    component_version_list: NotRequired[list[ComponentVersionDict]]
    next_token: NotRequired[str]
