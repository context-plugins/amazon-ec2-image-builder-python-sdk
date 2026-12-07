from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_recipe_summary import ContainerRecipeSummary, ContainerRecipeSummaryDict


class ListContainerRecipesResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    container_recipe_summary_list: Optional[list[ContainerRecipeSummary]] = Field(
        default=UNSET, alias="containerRecipeSummaryList"
    )
    """The list of container recipes returned for the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListContainerRecipesResponseDict(TypedDict):
    request_id: NotRequired[str]
    container_recipe_summary_list: NotRequired[list[ContainerRecipeSummaryDict]]
    next_token: NotRequired[str]
