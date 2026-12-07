from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.call_rate_limit_exceeded_exception import CallRateLimitExceededException
from ..models.client_exception import ClientException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_exception import ServiceException
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException
from ..models.service_unavailable_exception import ServiceUnavailableException

DistributeImageErrorBody: TypeAlias = (
    ClientException
    | ServiceQuotaExceededException
    | AccessDeniedException
    | ResourceNotFoundException
    | CallRateLimitExceededException
    | ServiceException
    | ServiceUnavailableException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _DistributeImageError:
    def map(self, status_code: int, content: bytes) -> DistributeImageErrorBody:
        match status_code:
            case 400:
                return decode_json[ClientException](content)
            case 402:
                return decode_json[ServiceQuotaExceededException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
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


distribute_image_error_mapper: Final[ErrorMapper[DistributeImageErrorBody]] = _DistributeImageError()
