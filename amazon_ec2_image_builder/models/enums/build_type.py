from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BuildType(str, Enum):
    """Indicates the type of build that created this image. The build can be initiated in the following ways:
    USER_INITIATED – A manual pipeline build request. SCHEDULED – A pipeline build initiated by a cron expression in the
    Image Builder pipeline, or from EventBridge. IMPORT – A VM import created the image to use as the base image for the
    recipe. IMPORT_ISO – An ISO disk import created the image."""

    USER_INITIATED = "USER_INITIATED"
    SCHEDULED = "SCHEDULED"
    IMPORT = "IMPORT"
    IMPORT_ISO = "IMPORT_ISO"

    __str__ = str.__str__


BuildTypeOrStr: TypeAlias = Annotated[BuildType | str, open_enum_validator(BuildType)]
