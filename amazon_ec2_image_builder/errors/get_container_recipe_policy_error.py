from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.call_rate_limit_exceeded_exception import CallRateLimitExceededException
from ..models.forbidden_exception import ForbiddenException
from ..models.invalid_request_exception import InvalidRequestException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_exception import ServiceException
from ..models.service_unavailable_exception import ServiceUnavailableException

GetContainerRecipePolicyErrorBody: TypeAlias = (
    InvalidRequestException
    | ForbiddenException
    | ResourceNotFoundException
    | CallRateLimitExceededException
    | ServiceException
    | ServiceUnavailableException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _GetContainerRecipePolicyError:
    def map(self, status_code: int, content: bytes) -> GetContainerRecipePolicyErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestException](content)
            case 403:
                return decode_json[ForbiddenException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 429:
                return decode_json[CallRateLimitExceededException](content)
            case 500:
                return decode_json[ServiceException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


get_container_recipe_policy_error_mapper: Final[
    ErrorMapper[GetContainerRecipePolicyErrorBody]
] = _GetContainerRecipePolicyError()
