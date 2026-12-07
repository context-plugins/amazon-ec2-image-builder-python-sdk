from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImageConfigurationStep(str, Enum):
    """The image configuration step where the failure occurred. Image Builder sets this property when the failure
    happened during post-distribution configuration, such as launch template updates or virtual machine (VM) export.
    This property doesn't appear for failures that occurred while Image Builder copied the image to the Region."""

    ASSOCIATE_LICENSES = "ASSOCIATE_LICENSES"
    UPDATE_LAUNCH_TEMPLATES = "UPDATE_LAUNCH_TEMPLATES"
    PUT_SSM_PARAMETERS = "PUT_SSM_PARAMETERS"
    UPDATE_FAST_LAUNCH_CONFIGURATIONS = "UPDATE_FAST_LAUNCH_CONFIGURATIONS"
    EXPORT_AMI = "EXPORT_AMI"

    __str__ = str.__str__


ImageConfigurationStepOrStr: TypeAlias = Annotated[
    ImageConfigurationStep | str, open_enum_validator(ImageConfigurationStep)
]
