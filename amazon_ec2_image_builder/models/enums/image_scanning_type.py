from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImageScanningType(str, Enum):
    TEST_INSTANCE_CVE = "TEST_INSTANCE_CVE"
    ON_DEMAND_AMI_CVE = "ON_DEMAND_AMI_CVE"

    __str__ = str.__str__


ImageScanningTypeOrStr: TypeAlias = Annotated[ImageScanningType | str, open_enum_validator(ImageScanningType)]
