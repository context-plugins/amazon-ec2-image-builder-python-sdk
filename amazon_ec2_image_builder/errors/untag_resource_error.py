from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.invalid_parameter_exception import InvalidParameterException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_exception import ServiceException

UntagResourceErrorBody: TypeAlias = InvalidParameterException | ResourceNotFoundException | ServiceException | RawError


@dataclass(frozen=True, slots=True)
class _UntagResourceError:
    def map(self, status_code: int, content: bytes) -> UntagResourceErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidParameterException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 500:
                return decode_json[ServiceException](content)
            case _:
                return RawError(status_code, content)


untag_resource_error_mapper: Final[ErrorMapper[UntagResourceErrorBody]] = _UntagResourceError()
