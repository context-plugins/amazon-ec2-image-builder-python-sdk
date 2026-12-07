from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.data_type import DataTypeOrStr


class SsmParameterConfiguration(SdkBaseModel):
    ami_account_id: Optional[str] = Field(default=UNSET, alias="amiAccountId")
    """Specify the account that will own the Parameter in a given Region. During distribution, this account must be
    specified in distribution settings as a target account for the Region."""

    parameter_name: str = Field(alias="parameterName")
    """This is the name of the Parameter in the target Region or account. The image distribution creates the Parameter
    if it doesn't already exist. Otherwise, it updates the parameter."""

    data_type: Optional[DataTypeOrStr] = Field(default=UNSET, alias="dataType")
    """The type of value the parameter contains. We recommend the aws:ec2:image data type."""


class SsmParameterConfigurationDict(TypedDict):
    ami_account_id: NotRequired[str]
    parameter_name: str
    data_type: NotRequired[DataTypeOrStr]
