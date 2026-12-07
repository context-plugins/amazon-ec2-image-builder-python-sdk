from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .component_summary import ComponentSummary, ComponentSummaryDict


class ListComponentBuildVersionsResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    component_summary_list: Optional[list[ComponentSummary]] = Field(default=UNSET, alias="componentSummaryList")
    """The list of component summaries. Each summary represents one build version of the specified component version, or
    of the components that your account owns if you didn't specify an ARN. Deprecated build versions aren't included."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListComponentBuildVersionsResponseDict(TypedDict):
    request_id: NotRequired[str]
    component_summary_list: NotRequired[list[ComponentSummaryDict]]
    next_token: NotRequired[str]
