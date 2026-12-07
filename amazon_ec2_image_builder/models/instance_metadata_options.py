from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceMetadataOptions(SdkBaseModel):
    http_tokens: Optional[str] = Field(default=UNSET, alias="httpTokens")
    """Indicates whether a signed token header is required for instance metadata retrieval requests. The values affect
    the response as follows: required – When you retrieve the IAM role credentials, version 2.0 credentials are returned
    in all cases. optional – You can include a signed token header in your request to retrieve instance metadata, or you
    can leave it out. If you include it, version 2.0 credentials are returned for the IAM role. Otherwise, version 1.0
    credentials are returned. If you don't set a value, the EC2 launch default applies to the build and test instances.
    That default depends on"""

    http_put_response_hop_limit: Optional[int] = Field(default=UNSET, alias="httpPutResponseHopLimit")
    """Limit the number of hops that an instance metadata request can traverse to reach its destination. If you don't
    set a value, the EC2 launch default for the instance applies. If HTTP tokens are required, container image builds
    need a minimum of two hops."""


class InstanceMetadataOptionsDict(TypedDict):
    http_tokens: NotRequired[str]
    http_put_response_hop_limit: NotRequired[int]
