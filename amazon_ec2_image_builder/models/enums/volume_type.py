from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VolumeType(str, Enum):
    """Overrides the volume type for the device."""

    STANDARD = "standard"
    IO1 = "io1"
    IO2 = "io2"
    GP2 = "gp2"
    GP3 = "gp3"
    SC1 = "sc1"
    ST1 = "st1"

    __str__ = str.__str__


VolumeTypeOrStr: TypeAlias = Annotated[VolumeType | str, open_enum_validator(VolumeType)]
