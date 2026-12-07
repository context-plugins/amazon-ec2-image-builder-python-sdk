from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ProductCodeListItem(SdkBaseModel):
    product_code_id: str = Field(alias="productCodeId")
    """For Amazon Web Services Marketplace components, this contains the product code ID that can be stamped onto an EC2
    AMI to ensure that components are billed correctly. If this property is empty, it might mean that the component is
    not published."""

    product_code_type: Literal["marketplace"] = Field(default="marketplace", alias="productCodeType")
    """The owner of the product code that's billed. If this property is empty, it might mean that the component is not
    published."""


class ProductCodeListItemDict(TypedDict):
    product_code_id: str
    product_code_type: Literal["marketplace"]
