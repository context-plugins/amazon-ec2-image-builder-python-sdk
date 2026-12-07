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
from ..errors.list_image_recipes_error import ListImageRecipesErrorBody, list_image_recipes_error_mapper
from ..models.list_image_recipes_request import ListImageRecipesRequest, ListImageRecipesRequestDict
from ..models.list_image_recipes_response import ListImageRecipesResponse
from ..server.server import Server


class Listimagerecipes:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListimagerecipesWithRawResponse(client, server, auth)

    def list_image_recipes(
        self,
        *,
        body: ListImageRecipesRequest | ListImageRecipesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListImageRecipesResponse:
        """Returns a list of image recipes.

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
        return unwrap(self._with_raw_response.list_image_recipes(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListimagerecipesWithRawResponse:
        return self._with_raw_response


class AsyncListimagerecipes:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListimagerecipesWithRawResponse(client, server, auth)

    async def list_image_recipes(
        self,
        *,
        body: ListImageRecipesRequest | ListImageRecipesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListImageRecipesResponse:
        """Returns a list of image recipes.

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
        return unwrap(await self._with_raw_response.list_image_recipes(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncListimagerecipesWithRawResponse:
        return self._with_raw_response


class ListimagerecipesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_image_recipes(
        self,
        *,
        body: ListImageRecipesRequest | ListImageRecipesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImageRecipesResponse, ListImageRecipesErrorBody]:
        """Returns a list of image recipes.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListImageRecipes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListImageRecipesRequest | ListImageRecipesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListImageRecipesResponse],
            error_mapper=list_image_recipes_error_mapper,
            request_options=request_options,
        )


class AsyncListimagerecipesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_image_recipes(
        self,
        *,
        body: ListImageRecipesRequest | ListImageRecipesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImageRecipesResponse, ListImageRecipesErrorBody]:
        """Returns a list of image recipes.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListImageRecipes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListImageRecipesRequest | ListImageRecipesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListImageRecipesResponse],
            error_mapper=list_image_recipes_error_mapper,
            request_options=request_options,
        )
