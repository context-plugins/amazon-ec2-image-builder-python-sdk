from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_recipe_summary import ImageRecipeSummary, ImageRecipeSummaryDict


class ListImageRecipesResponse(SdkBaseModel):
    request_id: Optional[str] = Field(default=UNSET, alias="requestId")
    """The request ID that uniquely identifies this request."""

    image_recipe_summary_list: Optional[list[ImageRecipeSummary]] = Field(default=UNSET, alias="imageRecipeSummaryList")
    """A list of ImageRecipeSummary objects that contain identifying characteristics for the image recipe, such as the
    name, the Amazon Resource Name (ARN), and the date created, along with other key details."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The next token used for paginated responses. When this field isn't empty, there are additional elements that the
    service hasn't included in this request. Use this token with the next request to retrieve additional objects."""


class ListImageRecipesResponseDict(TypedDict):
    request_id: NotRequired[str]
    image_recipe_summary_list: NotRequired[list[ImageRecipeSummaryDict]]
    next_token: NotRequired[str]
