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
from ..errors.create_infrastructure_configuration_error import (
    CreateInfrastructureConfigurationErrorBody,
    create_infrastructure_configuration_error_mapper,
)
from ..models.create_infrastructure_configuration_request import (
    CreateInfrastructureConfigurationRequest,
    CreateInfrastructureConfigurationRequestDict,
)
from ..models.create_infrastructure_configuration_response import CreateInfrastructureConfigurationResponse
from ..server.server import Server


class Createinfrastructureconfiguration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CreateinfrastructureconfigurationWithRawResponse(client, server, auth)

    def create_infrastructure_configuration(
        self,
        *,
        body: CreateInfrastructureConfigurationRequest | CreateInfrastructureConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateInfrastructureConfigurationResponse:
        """Creates a new infrastructure configuration. An infrastructure configuration defines the environment in which
        your image will be built and tested.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidRequestException; ResourceAlreadyExistsException; ResourceInUseException DryRunOperationException
                ForbiddenException ServiceException ServiceQuotaExceededException ServiceUnavailableException ``error``
                is ``ClientException | ServiceQuotaExceededException | ForbiddenException | DryRunOperationException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.create_infrastructure_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CreateinfrastructureconfigurationWithRawResponse:
        return self._with_raw_response


class AsyncCreateinfrastructureconfiguration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCreateinfrastructureconfigurationWithRawResponse(client, server, auth)

    async def create_infrastructure_configuration(
        self,
        *,
        body: CreateInfrastructureConfigurationRequest | CreateInfrastructureConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateInfrastructureConfigurationResponse:
        """Creates a new infrastructure configuration. An infrastructure configuration defines the environment in which
        your image will be built and tested.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidRequestException; ResourceAlreadyExistsException; ResourceInUseException DryRunOperationException
                ForbiddenException ServiceException ServiceQuotaExceededException ServiceUnavailableException ``error``
                is ``ClientException | ServiceQuotaExceededException | ForbiddenException | DryRunOperationException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_infrastructure_configuration(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCreateinfrastructureconfigurationWithRawResponse:
        return self._with_raw_response


class CreateinfrastructureconfigurationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_infrastructure_configuration(
        self,
        *,
        body: CreateInfrastructureConfigurationRequest | CreateInfrastructureConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateInfrastructureConfigurationResponse, CreateInfrastructureConfigurationErrorBody]:
        """Creates a new infrastructure configuration. An infrastructure configuration defines the environment in which
        your image will be built and tested.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/CreateInfrastructureConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CreateInfrastructureConfigurationRequest | CreateInfrastructureConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateInfrastructureConfigurationResponse],
            error_mapper=create_infrastructure_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncCreateinfrastructureconfigurationWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def create_infrastructure_configuration(
        self,
        *,
        body: CreateInfrastructureConfigurationRequest | CreateInfrastructureConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateInfrastructureConfigurationResponse, CreateInfrastructureConfigurationErrorBody]:
        """Creates a new infrastructure configuration. An infrastructure configuration defines the environment in which
        your image will be built and tested.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/CreateInfrastructureConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                CreateInfrastructureConfigurationRequest | CreateInfrastructureConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateInfrastructureConfigurationResponse],
            error_mapper=create_infrastructure_configuration_error_mapper,
            request_options=request_options,
        )
