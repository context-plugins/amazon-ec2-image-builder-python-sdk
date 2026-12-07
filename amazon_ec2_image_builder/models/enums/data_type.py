from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataType(str, Enum):
    """The type of value the parameter contains. We recommend the aws:ec2:image data type."""

    TEXT = "text"
    AWS_EC2_IMAGE = "aws:ec2:image"

    __str__ = str.__str__


DataTypeOrStr: TypeAlias = Annotated[DataType | str, open_enum_validator(DataType)]
