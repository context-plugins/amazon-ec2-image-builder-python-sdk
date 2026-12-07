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
from ..errors.list_container_recipes_error import ListContainerRecipesErrorBody, list_container_recipes_error_mapper
from ..models.list_container_recipes_request import ListContainerRecipesRequest, ListContainerRecipesRequestDict
from ..models.list_container_recipes_response import ListContainerRecipesResponse
from ..server.server import Server


class Listcontainerrecipes:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListcontainerrecipesWithRawResponse(client, server, auth)

    def list_container_recipes(
        self,
        *,
        body: ListContainerRecipesRequest | ListContainerRecipesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListContainerRecipesResponse:
        """Returns a list of container recipes.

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
        return unwrap(self._with_raw_response.list_container_recipes(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListcontainerrecipesWithRawResponse:
        return self._with_raw_response


class AsyncListcontainerrecipes:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListcontainerrecipesWithRawResponse(client, server, auth)

    async def list_container_recipes(
        self,
        *,
        body: ListContainerRecipesRequest | ListContainerRecipesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListContainerRecipesResponse:
        """Returns a list of container recipes.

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
        return unwrap(await self._with_raw_response.list_container_recipes(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncListcontainerrecipesWithRawResponse:
        return self._with_raw_response


class ListcontainerrecipesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_container_recipes(
        self,
        *,
        body: ListContainerRecipesRequest | ListContainerRecipesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListContainerRecipesResponse, ListContainerRecipesErrorBody]:
        """Returns a list of container recipes.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListContainerRecipes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListContainerRecipesRequest | ListContainerRecipesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListContainerRecipesResponse],
            error_mapper=list_container_recipes_error_mapper,
            request_options=request_options,
        )


class AsyncListcontainerrecipesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_container_recipes(
        self,
        *,
        body: ListContainerRecipesRequest | ListContainerRecipesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListContainerRecipesResponse, ListContainerRecipesErrorBody]:
        """Returns a list of container recipes.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListContainerRecipes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListContainerRecipesRequest | ListContainerRecipesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListContainerRecipesResponse],
            error_mapper=list_container_recipes_error_mapper,
            request_options=request_options,
        )
