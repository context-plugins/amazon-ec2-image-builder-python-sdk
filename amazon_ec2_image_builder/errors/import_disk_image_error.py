from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.client_exception import ClientException
from ..models.service_exception import ServiceException
from ..models.service_unavailable_exception import ServiceUnavailableException
from ..models.too_many_requests_exception import TooManyRequestsException

ImportDiskImageErrorBody: TypeAlias = (
    ClientException
    | AccessDeniedException
    | TooManyRequestsException
    | ServiceException
    | ServiceUnavailableException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ImportDiskImageError:
    def map(self, status_code: int, content: bytes) -> ImportDiskImageErrorBody:
        match status_code:
            case 400:
                return decode_json[ClientException](content)
            case 403:
                return decode_json[AccessDeniedException](content)
            case 429:
                return decode_json[TooManyRequestsException](content)
            case 500:
                return decode_json[ServiceException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


import_disk_image_error_mapper: Final[ErrorMapper[ImportDiskImageErrorBody]] = _ImportDiskImageError()
