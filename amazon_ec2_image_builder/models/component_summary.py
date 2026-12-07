from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .component_state import ComponentState, ComponentStateDict
from .enums.platform import PlatformOrStr
from .enums.type import TypeOrStr


class ComponentSummary(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the component."""

    name: Optional[str] = UNSET
    """The name of the component."""

    version: Optional[str] = UNSET
    """The version of the component."""

    platform: Optional[PlatformOrStr] = UNSET
    """The operating system platform of the component."""

    supported_os_versions: Optional[list[str]] = Field(default=UNSET, alias="supportedOsVersions")
    """The operating system (OS) version that the component supports. If the OS information is available, Image Builder
    performs a prefix match against the base image OS version during image recipe creation."""

    state: Optional[ComponentState] = UNSET
    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    """The component type specifies whether Image Builder uses the component to build the image or only to test it."""

    owner: Optional[str] = UNSET
    """The owner of the component. The value is your account ID for components that you own, the sharing account's ID
    for shared components, or Amazon, ThirdParty, or AWSMarketplace."""

    description: Optional[str] = UNSET
    """The description of the component."""

    change_description: Optional[str] = Field(default=UNSET, alias="changeDescription")
    """The change description for this version of the component."""

    date_created: Optional[str] = Field(default=UNSET, alias="dateCreated")
    """The date that Image Builder created this version of the component."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags that apply to the component."""

    publisher: Optional[str] = UNSET
    """Contains the name of the publisher if this is a third-party component. Otherwise, this property is empty."""

    obfuscate: Optional[bool] = UNSET
    """Indicates whether component source is hidden from view in the console, and from component detail results for API,
    CLI, or SDK operations."""


class ComponentSummaryDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    version: NotRequired[str]
    platform: NotRequired[PlatformOrStr]
    supported_os_versions: NotRequired[list[str]]
    state: NotRequired[ComponentStateDict]
    type_: NotRequired[TypeOrStr]
    owner: NotRequired[str]
    description: NotRequired[str]
    change_description: NotRequired[str]
    date_created: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    publisher: NotRequired[str]
    obfuscate: NotRequired[bool]
