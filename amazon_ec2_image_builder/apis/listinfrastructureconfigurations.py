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
from ..errors.list_infrastructure_configurations_error import (
    ListInfrastructureConfigurationsErrorBody,
    list_infrastructure_configurations_error_mapper,
)
from ..models.list_infrastructure_configurations_request import (
    ListInfrastructureConfigurationsRequest,
    ListInfrastructureConfigurationsRequestDict,
)
from ..models.list_infrastructure_configurations_response import ListInfrastructureConfigurationsResponse
from ..server.server import Server


class Listinfrastructureconfigurations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListinfrastructureconfigurationsWithRawResponse(client, server, auth)

    def list_infrastructure_configurations(
        self,
        *,
        body: ListInfrastructureConfigurationsRequest | ListInfrastructureConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListInfrastructureConfigurationsResponse:
        """Returns a list of infrastructure configurations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidPaginationTokenException;
                InvalidRequestException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_infrastructure_configurations(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ListinfrastructureconfigurationsWithRawResponse:
        return self._with_raw_response


class AsyncListinfrastructureconfigurations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListinfrastructureconfigurationsWithRawResponse(client, server, auth)

    async def list_infrastructure_configurations(
        self,
        *,
        body: ListInfrastructureConfigurationsRequest | ListInfrastructureConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListInfrastructureConfigurationsResponse:
        """Returns a list of infrastructure configurations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidPaginationTokenException;
                InvalidRequestException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_infrastructure_configurations(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncListinfrastructureconfigurationsWithRawResponse:
        return self._with_raw_response


class ListinfrastructureconfigurationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_infrastructure_configurations(
        self,
        *,
        body: ListInfrastructureConfigurationsRequest | ListInfrastructureConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInfrastructureConfigurationsResponse, ListInfrastructureConfigurationsErrorBody]:
        """Returns a list of infrastructure configurations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListInfrastructureConfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ListInfrastructureConfigurationsRequest | ListInfrastructureConfigurationsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListInfrastructureConfigurationsResponse],
            error_mapper=list_infrastructure_configurations_error_mapper,
            request_options=request_options,
        )


class AsyncListinfrastructureconfigurationsWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def list_infrastructure_configurations(
        self,
        *,
        body: ListInfrastructureConfigurationsRequest | ListInfrastructureConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInfrastructureConfigurationsResponse, ListInfrastructureConfigurationsErrorBody]:
        """Returns a list of infrastructure configurations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListInfrastructureConfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ListInfrastructureConfigurationsRequest | ListInfrastructureConfigurationsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListInfrastructureConfigurationsResponse],
            error_mapper=list_infrastructure_configurations_error_mapper,
            request_options=request_options,
        )
