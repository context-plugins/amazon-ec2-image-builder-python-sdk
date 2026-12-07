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
from ..errors.create_image_recipe_error import CreateImageRecipeErrorBody, create_image_recipe_error_mapper
from ..models.create_image_recipe_request import CreateImageRecipeRequest, CreateImageRecipeRequestDict
from ..models.create_image_recipe_response import CreateImageRecipeResponse
from ..server.server import Server


class Createimagerecipe:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CreateimagerecipeWithRawResponse(client, server, auth)

    def create_image_recipe(
        self,
        *,
        body: CreateImageRecipeRequest | CreateImageRecipeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateImageRecipeResponse:
        """Creates a new image recipe. Image recipes define how images are configured, tested, and assessed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidRequestException; InvalidVersionNumberException; ResourceAlreadyExistsException;
                ResourceInUseException DryRunOperationException ForbiddenException ServiceException
                ServiceQuotaExceededException ServiceUnavailableException ``error`` is ``ClientException |
                ServiceQuotaExceededException | ForbiddenException | DryRunOperationException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.create_image_recipe(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> CreateimagerecipeWithRawResponse:
        return self._with_raw_response


class AsyncCreateimagerecipe:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCreateimagerecipeWithRawResponse(client, server, auth)

    async def create_image_recipe(
        self,
        *,
        body: CreateImageRecipeRequest | CreateImageRecipeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateImageRecipeResponse:
        """Creates a new image recipe. Image recipes define how images are configured, tested, and assessed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidRequestException; InvalidVersionNumberException; ResourceAlreadyExistsException;
                ResourceInUseException DryRunOperationException ForbiddenException ServiceException
                ServiceQuotaExceededException ServiceUnavailableException ``error`` is ``ClientException |
                ServiceQuotaExceededException | ForbiddenException | DryRunOperationException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.create_image_recipe(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCreateimagerecipeWithRawResponse:
        return self._with_raw_response


class CreateimagerecipeWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_image_recipe(
        self,
        *,
        body: CreateImageRecipeRequest | CreateImageRecipeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateImageRecipeResponse, CreateImageRecipeErrorBody]:
        """Creates a new image recipe. Image recipes define how images are configured, tested, and assessed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/CreateImageRecipe"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateImageRecipeRequest | CreateImageRecipeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateImageRecipeResponse],
            error_mapper=create_image_recipe_error_mapper,
            request_options=request_options,
        )


class AsyncCreateimagerecipeWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_image_recipe(
        self,
        *,
        body: CreateImageRecipeRequest | CreateImageRecipeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateImageRecipeResponse, CreateImageRecipeErrorBody]:
        """Creates a new image recipe. Image recipes define how images are configured, tested, and assessed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/CreateImageRecipe"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateImageRecipeRequest | CreateImageRecipeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateImageRecipeResponse],
            error_mapper=create_image_recipe_error_mapper,
            request_options=request_options,
        )
