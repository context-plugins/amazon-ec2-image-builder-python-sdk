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
from ..errors.get_distribution_configuration_error import (
    GetDistributionConfigurationErrorBody,
    get_distribution_configuration_error_mapper,
)
from ..models.get_distribution_configuration_response import GetDistributionConfigurationResponse
from ..server.server import Server


class Getdistributionconfiguration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetdistributionconfigurationWithRawResponse(client, server, auth)

    def get_distribution_configuration(
        self, distribution_configuration_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDistributionConfigurationResponse:
        """Retrieves a distribution configuration.

        Args:
            distribution_configuration_arn: The Amazon Resource Name (ARN) of the distribution configuration that you
                want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.get_distribution_configuration(
                distribution_configuration_arn, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> GetdistributionconfigurationWithRawResponse:
        return self._with_raw_response


class AsyncGetdistributionconfiguration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetdistributionconfigurationWithRawResponse(client, server, auth)

    async def get_distribution_configuration(
        self, distribution_configuration_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDistributionConfigurationResponse:
        """Retrieves a distribution configuration.

        Args:
            distribution_configuration_arn: The Amazon Resource Name (ARN) of the distribution configuration that you
                want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_distribution_configuration(
                distribution_configuration_arn, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncGetdistributionconfigurationWithRawResponse:
        return self._with_raw_response


class GetdistributionconfigurationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_distribution_configuration(
        self, distribution_configuration_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDistributionConfigurationResponse, GetDistributionConfigurationErrorBody]:
        """Retrieves a distribution configuration.

        Args:
            distribution_configuration_arn: The Amazon Resource Name (ARN) of the distribution configuration that you
                want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetDistributionConfiguration"),
            query_params=[param[str]("distributionConfigurationArn", distribution_configuration_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDistributionConfigurationResponse],
            error_mapper=get_distribution_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncGetdistributionconfigurationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_distribution_configuration(
        self, distribution_configuration_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDistributionConfigurationResponse, GetDistributionConfigurationErrorBody]:
        """Retrieves a distribution configuration.

        Args:
            distribution_configuration_arn: The Amazon Resource Name (ARN) of the distribution configuration that you
                want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetDistributionConfiguration"),
            query_params=[param[str]("distributionConfigurationArn", distribution_configuration_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDistributionConfigurationResponse],
            error_mapper=get_distribution_configuration_error_mapper,
            request_options=request_options,
        )
