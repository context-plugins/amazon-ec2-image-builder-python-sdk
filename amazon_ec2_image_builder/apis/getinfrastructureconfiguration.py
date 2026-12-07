from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_infrastructure_configuration_error import (
    GetInfrastructureConfigurationErrorBody,
    get_infrastructure_configuration_error_mapper,
)
from ..models.get_infrastructure_configuration_response import GetInfrastructureConfigurationResponse
from ..server.server import Server


class Getinfrastructureconfiguration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetinfrastructureconfigurationWithRawResponse(client, server, auth)

    def get_infrastructure_configuration(
        self, infrastructure_configuration_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetInfrastructureConfigurationResponse:
        """Retrieves an infrastructure configuration.

        Args:
            infrastructure_configuration_arn: The Amazon Resource Name (ARN) of the infrastructure configuration that
                you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.get_infrastructure_configuration(
                infrastructure_configuration_arn, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> GetinfrastructureconfigurationWithRawResponse:
        return self._with_raw_response


class AsyncGetinfrastructureconfiguration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetinfrastructureconfigurationWithRawResponse(client, server, auth)

    async def get_infrastructure_configuration(
        self, infrastructure_configuration_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetInfrastructureConfigurationResponse:
        """Retrieves an infrastructure configuration.

        Args:
            infrastructure_configuration_arn: The Amazon Resource Name (ARN) of the infrastructure configuration that
                you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_infrastructure_configuration(
                infrastructure_configuration_arn, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncGetinfrastructureconfigurationWithRawResponse:
        return self._with_raw_response


class GetinfrastructureconfigurationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_infrastructure_configuration(
        self, infrastructure_configuration_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetInfrastructureConfigurationResponse, GetInfrastructureConfigurationErrorBody]:
        """Retrieves an infrastructure configuration.

        Args:
            infrastructure_configuration_arn: The Amazon Resource Name (ARN) of the infrastructure configuration that
                you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetInfrastructureConfiguration"),
            query_params=[param[str]("infrastructureConfigurationArn", infrastructure_configuration_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetInfrastructureConfigurationResponse],
            error_mapper=get_infrastructure_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncGetinfrastructureconfigurationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_infrastructure_configuration(
        self, infrastructure_configuration_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetInfrastructureConfigurationResponse, GetInfrastructureConfigurationErrorBody]:
        """Retrieves an infrastructure configuration.

        Args:
            infrastructure_configuration_arn: The Amazon Resource Name (ARN) of the infrastructure configuration that
                you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetInfrastructureConfiguration"),
            query_params=[param[str]("infrastructureConfigurationArn", infrastructure_configuration_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetInfrastructureConfigurationResponse],
            error_mapper=get_infrastructure_configuration_error_mapper,
            request_options=request_options,
        )
