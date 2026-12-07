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
from ..errors.list_distribution_configurations_error import (
    ListDistributionConfigurationsErrorBody,
    list_distribution_configurations_error_mapper,
)
from ..models.list_distribution_configurations_request import (
    ListDistributionConfigurationsRequest,
    ListDistributionConfigurationsRequestDict,
)
from ..models.list_distribution_configurations_response import ListDistributionConfigurationsResponse
from ..server.server import Server


class Listdistributionconfigurations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListdistributionconfigurationsWithRawResponse(client, server, auth)

    def list_distribution_configurations(
        self,
        *,
        body: ListDistributionConfigurationsRequest | ListDistributionConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDistributionConfigurationsResponse:
        """Returns a list of distribution configurations.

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
            self._with_raw_response.list_distribution_configurations(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ListdistributionconfigurationsWithRawResponse:
        return self._with_raw_response


class AsyncListdistributionconfigurations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListdistributionconfigurationsWithRawResponse(client, server, auth)

    async def list_distribution_configurations(
        self,
        *,
        body: ListDistributionConfigurationsRequest | ListDistributionConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDistributionConfigurationsResponse:
        """Returns a list of distribution configurations.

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
            await self._with_raw_response.list_distribution_configurations(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncListdistributionconfigurationsWithRawResponse:
        return self._with_raw_response


class ListdistributionconfigurationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_distribution_configurations(
        self,
        *,
        body: ListDistributionConfigurationsRequest | ListDistributionConfigurationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDistributionConfigurationsResponse, ListDistributionConfigurationsErrorBody]:
        """Returns a list of distribution configurations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListDistributionConfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListDistributionConfigurationsRequest | ListDistributionConfigurationsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDistributionConfigurationsResponse],
            error_mapper=list_distribution_configurations_error_mapper,
            request_options=request_options,
        )


class AsyncListdistributionconfigurationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_distribution_configurations(
        self,
        *,
        body: ListDistributionConfigurationsRequest | ListDistributionConfigurationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDistributionConfigurationsResponse, ListDistributionConfigurationsErrorBody]:
        """Returns a list of distribution configurations.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListDistributionConfigurations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListDistributionConfigurationsRequest | ListDistributionConfigurationsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDistributionConfigurationsResponse],
            error_mapper=list_distribution_configurations_error_mapper,
            request_options=request_options,
        )
