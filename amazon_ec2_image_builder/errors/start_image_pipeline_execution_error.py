from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.call_rate_limit_exceeded_exception import CallRateLimitExceededException
from ..models.client_exception import ClientException
from ..models.forbidden_exception import ForbiddenException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.service_exception import ServiceException
from ..models.service_unavailable_exception import ServiceUnavailableException

StartImagePipelineExecutionErrorBody: TypeAlias = (
    ClientException
    | ForbiddenException
    | ResourceNotFoundException
    | CallRateLimitExceededException
    | ServiceException
    | ServiceUnavailableException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _StartImagePipelineExecutionError:
    def map(self, status_code: int, content: bytes) -> StartImagePipelineExecutionErrorBody:
        match status_code:
            case 400:
                return decode_json[ClientException](content)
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


start_image_pipeline_execution_error_mapper: Final[
    ErrorMapper[StartImagePipelineExecutionErrorBody]
] = _StartImagePipelineExecutionError()
