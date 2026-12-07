from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.call_rate_limit_exceeded_exception import CallRateLimitExceededException
from ..models.client_exception import ClientException
from ..models.dry_run_operation_exception import DryRunOperationException
from ..models.forbidden_exception import ForbiddenException
from ..models.service_exception import ServiceException
from ..models.service_quota_exceeded_exception import ServiceQuotaExceededException
from ..models.service_unavailable_exception import ServiceUnavailableException

CreateInfrastructureConfigurationErrorBody: TypeAlias = (
    ClientException
    | ServiceQuotaExceededException
    | ForbiddenException
    | DryRunOperationException
    | CallRateLimitExceededException
    | ServiceException
    | ServiceUnavailableException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateInfrastructureConfigurationError:
    def map(self, status_code: int, content: bytes) -> CreateInfrastructureConfigurationErrorBody:
        match status_code:
            case 400:
                return decode_json[ClientException](content)
            case 402:
                return decode_json[ServiceQuotaExceededException](content)
            case 403:
                return decode_json[ForbiddenException](content)
            case 412:
                return decode_json[DryRunOperationException](content)
            case 429:
                return decode_json[CallRateLimitExceededException](content)
            case 500:
                return decode_json[ServiceException](content)
            case 503:
                return decode_json[ServiceUnavailableException](content)
            case _:
                return RawError(status_code, content)


create_infrastructure_configuration_error_mapper: Final[
    ErrorMapper[CreateInfrastructureConfigurationErrorBody]
] = _CreateInfrastructureConfigurationError()
