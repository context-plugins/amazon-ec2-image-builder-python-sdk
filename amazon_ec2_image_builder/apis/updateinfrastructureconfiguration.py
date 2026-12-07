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
from ..errors.update_infrastructure_configuration_error import (
    UpdateInfrastructureConfigurationErrorBody,
    update_infrastructure_configuration_error_mapper,
)
from ..models.update_infrastructure_configuration_request import (
    UpdateInfrastructureConfigurationRequest,
    UpdateInfrastructureConfigurationRequestDict,
)
from ..models.update_infrastructure_configuration_response import UpdateInfrastructureConfigurationResponse
from ..server.server import Server


class Updateinfrastructureconfiguration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UpdateinfrastructureconfigurationWithRawResponse(client, server, auth)

    def update_infrastructure_configuration(
        self,
        *,
        body: UpdateInfrastructureConfigurationRequest | UpdateInfrastructureConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateInfrastructureConfigurationResponse:
        """Updates an infrastructure configuration. An infrastructure configuration defines the environment in which
        Image Builder builds and tests your image. This operation doesn't support selective updates. The request
        replaces the configuration, so include every setting that you want to keep. Omitted optional properties are
        cleared.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidRequestException; ResourceInUseException ForbiddenException ServiceException
                ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.update_infrastructure_configuration(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> UpdateinfrastructureconfigurationWithRawResponse:
        return self._with_raw_response


class AsyncUpdateinfrastructureconfiguration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUpdateinfrastructureconfigurationWithRawResponse(client, server, auth)

    async def update_infrastructure_configuration(
        self,
        *,
        body: UpdateInfrastructureConfigurationRequest | UpdateInfrastructureConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateInfrastructureConfigurationResponse:
        """Updates an infrastructure configuration. An infrastructure configuration defines the environment in which
        Image Builder builds and tests your image. This operation doesn't support selective updates. The request
        replaces the configuration, so include every setting that you want to keep. Omitted optional properties are
        cleared.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidRequestException; ResourceInUseException ForbiddenException ServiceException
                ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_infrastructure_configuration(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncUpdateinfrastructureconfigurationWithRawResponse:
        return self._with_raw_response


class UpdateinfrastructureconfigurationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def update_infrastructure_configuration(
        self,
        *,
        body: UpdateInfrastructureConfigurationRequest | UpdateInfrastructureConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateInfrastructureConfigurationResponse, UpdateInfrastructureConfigurationErrorBody]:
        """Updates an infrastructure configuration. An infrastructure configuration defines the environment in which
        Image Builder builds and tests your image. This operation doesn't support selective updates. The request
        replaces the configuration, so include every setting that you want to keep. Omitted optional properties are
        cleared.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/UpdateInfrastructureConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                UpdateInfrastructureConfigurationRequest | UpdateInfrastructureConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateInfrastructureConfigurationResponse],
            error_mapper=update_infrastructure_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncUpdateinfrastructureconfigurationWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def update_infrastructure_configuration(
        self,
        *,
        body: UpdateInfrastructureConfigurationRequest | UpdateInfrastructureConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateInfrastructureConfigurationResponse, UpdateInfrastructureConfigurationErrorBody]:
        """Updates an infrastructure configuration. An infrastructure configuration defines the environment in which
        Image Builder builds and tests your image. This operation doesn't support selective updates. The request
        replaces the configuration, so include every setting that you want to keep. Omitted optional properties are
        cleared.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/UpdateInfrastructureConfiguration"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                UpdateInfrastructureConfigurationRequest | UpdateInfrastructureConfigurationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateInfrastructureConfigurationResponse],
            error_mapper=update_infrastructure_configuration_error_mapper,
            request_options=request_options,
        )
