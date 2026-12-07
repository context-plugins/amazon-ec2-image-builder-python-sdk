from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_distribution_configuration_error import (
    CreateDistributionConfigurationErrorBody,
    create_distribution_configuration_error_mapper,
)
from ..models.create_distribution_configuration_request import (
    CreateDistributionConfigurationRequest,
    CreateDistributionConfigurationRequestDict,
)
from ..models.create_distribution_configuration_response import CreateDistributionConfigurationResponse
from ..server.server import Server


class Createdistributionconfiguration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CreatedistributionconfigurationWithRawResponse(client, server, auth)

    def create_distribution_configuration(
        self,
        *,
        body: CreateDistributionConfigurationRequest | CreateDistributionConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDistributionConfigurationResponse:
        """Creates a new distribution configuration. Distribution configurations define and configure the outputs for
        your images, including the target Regions, accounts, and settings for each Region.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidParameterCombinationException; InvalidRequestException; ResourceAlreadyExistsException;
                ResourceInUseException DryRunOperationException ForbiddenException ServiceException
                ServiceQuotaExceededException ServiceUnavailableException ``error`` is ``ClientException |
                ServiceQuotaExceededException | ForbiddenException | DryRunOperationException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.create_distribution_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CreatedistributionconfigurationWithRawResponse:
        return self._with_raw_response


class AsyncCreatedistributionconfiguration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCreatedistributionconfigurationWithRawResponse(client, server, auth)

    async def create_distribution_configuration(
        self,
        *,
        body: CreateDistributionConfigurationRequest | CreateDistributionConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDistributionConfigurationResponse:
        """Creates a new distribution configuration. Distribution configurations define and configure the outputs for
        your images, including the target Regions, accounts, and settings for each Region.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidParameterCombinationException; InvalidRequestException; ResourceAlreadyExistsException;
                ResourceInUseException DryRunOperationException ForbiddenException ServiceException
                ServiceQuotaExceededException ServiceUnavailableException ``error`` is ``ClientException |
                ServiceQuotaExceededException | ForbiddenException | DryRunOperationException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_distribution_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCreatedistributionconfigurationWithRawResponse:
        return self._with_raw_response


class CreatedistributionconfigurationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_distribution_configuration(
        self,
        *,
        body: CreateDistributionConfigurationRequest | CreateDistributionConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDistributionConfigurationResponse, CreateDistributionConfigurationErrorBody]:
        """Creates a new distribution configuration. Distribution configurations define and configure the outputs for
        your images, including the target Regions, accounts, and settings for each Region.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/CreateDistributionConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateDistributionConfigurationRequest | CreateDistributionConfigurationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDistributionConfigurationResponse],
            error_mapper=create_distribution_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncCreatedistributionconfigurationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_distribution_configuration(
        self,
        *,
        body: CreateDistributionConfigurationRequest | CreateDistributionConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDistributionConfigurationResponse, CreateDistributionConfigurationErrorBody]:
        """Creates a new distribution configuration. Distribution configurations define and configure the outputs for
        your images, including the target Regions, accounts, and settings for each Region.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/CreateDistributionConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateDistributionConfigurationRequest | CreateDistributionConfigurationRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDistributionConfigurationResponse],
            error_mapper=create_distribution_configuration_error_mapper,
            request_options=request_options,
        )
