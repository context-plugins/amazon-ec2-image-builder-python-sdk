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
from ..errors.get_container_recipe_error import GetContainerRecipeErrorBody, get_container_recipe_error_mapper
from ..models.get_container_recipe_response import GetContainerRecipeResponse
from ..server.server import Server


class Getcontainerrecipe:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetcontainerrecipeWithRawResponse(client, server, auth)

    def get_container_recipe(
        self, container_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetContainerRecipeResponse:
        """Retrieves a container recipe.

        Args:
            container_recipe_arn: The Amazon Resource Name (ARN) of the container recipe to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.get_container_recipe(container_recipe_arn, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> GetcontainerrecipeWithRawResponse:
        return self._with_raw_response


class AsyncGetcontainerrecipe:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetcontainerrecipeWithRawResponse(client, server, auth)

    async def get_container_recipe(
        self, container_recipe_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetContainerRecipeResponse:
        """Retrieves a container recipe.

        Args:
            container_recipe_arn: The Amazon Resource Name (ARN) of the container recipe to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_container_recipe(container_recipe_arn, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncGetcontainerrecipeWithRawResponse:
        return self._with_raw_response


class GetcontainerrecipeWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_container_recipe(
        self, container_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetContainerRecipeResponse, GetContainerRecipeErrorBody]:
        """Retrieves a container recipe.

        Args:
            container_recipe_arn: The Amazon Resource Name (ARN) of the container recipe to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetContainerRecipe"),
            query_params=[param[str]("containerRecipeArn", container_recipe_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetContainerRecipeResponse],
            error_mapper=get_container_recipe_error_mapper,
            request_options=request_options,
        )


class AsyncGetcontainerrecipeWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_container_recipe(
        self, container_recipe_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetContainerRecipeResponse, GetContainerRecipeErrorBody]:
        """Retrieves a container recipe.

        Args:
            container_recipe_arn: The Amazon Resource Name (ARN) of the container recipe to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetContainerRecipe"),
            query_params=[param[str]("containerRecipeArn", container_recipe_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetContainerRecipeResponse],
            error_mapper=get_container_recipe_error_mapper,
            request_options=request_options,
        )
