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
from ..errors.create_container_recipe_error import CreateContainerRecipeErrorBody, create_container_recipe_error_mapper
from ..models.create_container_recipe_request import CreateContainerRecipeRequest, CreateContainerRecipeRequestDict
from ..models.create_container_recipe_response import CreateContainerRecipeResponse
from ..server.server import Server


class Createcontainerrecipe:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CreatecontainerrecipeWithRawResponse(client, server, auth)

    def create_container_recipe(
        self,
        *,
        body: CreateContainerRecipeRequest | CreateContainerRecipeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateContainerRecipeResponse:
        """Creates a new container recipe. Container recipes define how images are configured, tested, and assessed.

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
        return unwrap(self._with_raw_response.create_container_recipe(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> CreatecontainerrecipeWithRawResponse:
        return self._with_raw_response


class AsyncCreatecontainerrecipe:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCreatecontainerrecipeWithRawResponse(client, server, auth)

    async def create_container_recipe(
        self,
        *,
        body: CreateContainerRecipeRequest | CreateContainerRecipeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateContainerRecipeResponse:
        """Creates a new container recipe. Container recipes define how images are configured, tested, and assessed.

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
        return unwrap(await self._with_raw_response.create_container_recipe(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCreatecontainerrecipeWithRawResponse:
        return self._with_raw_response


class CreatecontainerrecipeWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_container_recipe(
        self,
        *,
        body: CreateContainerRecipeRequest | CreateContainerRecipeRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateContainerRecipeResponse, CreateContainerRecipeErrorBody]:
        """Creates a new container recipe. Container recipes define how images are configured, tested, and assessed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/CreateContainerRecipe"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateContainerRecipeRequest | CreateContainerRecipeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateContainerRecipeResponse],
            error_mapper=create_container_recipe_error_mapper,
            request_options=request_options,
        )


class AsyncCreatecontainerrecipeWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_container_recipe(
        self,
        *,
        body: CreateContainerRecipeRequest | CreateContainerRecipeRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateContainerRecipeResponse, CreateContainerRecipeErrorBody]:
        """Creates a new container recipe. Container recipes define how images are configured, tested, and assessed.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/CreateContainerRecipe"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateContainerRecipeRequest | CreateContainerRecipeRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateContainerRecipeResponse],
            error_mapper=create_container_recipe_error_mapper,
            request_options=request_options,
        )
