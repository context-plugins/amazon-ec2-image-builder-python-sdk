from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MaximumSeverityLabel(str, Enum):
    """The maximum severity allowed for findings on the output AMI. A finding above this severity fails the image,
    unless fixAvailable excludes it. Valid values are INFORMATIONAL, LOW, MEDIUM, and HIGH. A CRITICAL finding that
    counts always fails the image."""

    INFORMATIONAL = "INFORMATIONAL"
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

    __str__ = str.__str__


MaximumSeverityLabelOrStr: TypeAlias = Annotated[MaximumSeverityLabel | str, open_enum_validator(MaximumSeverityLabel)]
