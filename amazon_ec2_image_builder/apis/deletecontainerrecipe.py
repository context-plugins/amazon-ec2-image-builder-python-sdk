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
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_container_recipe_error import DeleteContainerRecipeErrorBody, delete_container_recipe_error_mapper
from ..models.delete_container_recipe_response import DeleteContainerRecipeResponse
from ..server.server import Server


class Deletecontainerrecipe:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeletecontainerrecipeWithRawResponse(client, server, auth)

    def delete_container_recipe(
        self, container_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteContainerRecipeResponse:
        """Deletes a container recipe. The request fails with ResourceDependencyException if the recipe is shared with
        other accounts, or if an image pipeline references it.

        Args:
            container_recipe_arn: The Amazon Resource Name (ARN) of the container recipe to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException;
                ResourceDependencyException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_container_recipe(container_recipe_arn, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> DeletecontainerrecipeWithRawResponse:
        return self._with_raw_response


class AsyncDeletecontainerrecipe:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeletecontainerrecipeWithRawResponse(client, server, auth)

    async def delete_container_recipe(
        self, container_recipe_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteContainerRecipeResponse:
        """Deletes a container recipe. The request fails with ResourceDependencyException if the recipe is shared with
        other accounts, or if an image pipeline references it.

        Args:
            container_recipe_arn: The Amazon Resource Name (ARN) of the container recipe to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException;
                ResourceDependencyException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_container_recipe(container_recipe_arn, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDeletecontainerrecipeWithRawResponse:
        return self._with_raw_response


class DeletecontainerrecipeWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_container_recipe(
        self, container_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteContainerRecipeResponse, DeleteContainerRecipeErrorBody]:
        """Deletes a container recipe. The request fails with ResourceDependencyException if the recipe is shared with
        other accounts, or if an image pipeline references it.

        Args:
            container_recipe_arn: The Amazon Resource Name (ARN) of the container recipe to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/DeleteContainerRecipe"),
            query_params=[param[str]("containerRecipeArn", container_recipe_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteContainerRecipeResponse],
            error_mapper=delete_container_recipe_error_mapper,
            request_options=request_options,
        )


class AsyncDeletecontainerrecipeWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_container_recipe(
        self, container_recipe_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteContainerRecipeResponse, DeleteContainerRecipeErrorBody]:
        """Deletes a container recipe. The request fails with ResourceDependencyException if the recipe is shared with
        other accounts, or if an image pipeline references it.

        Args:
            container_recipe_arn: The Amazon Resource Name (ARN) of the container recipe to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/DeleteContainerRecipe"),
            query_params=[param[str]("containerRecipeArn", container_recipe_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteContainerRecipeResponse],
            error_mapper=delete_container_recipe_error_mapper,
            request_options=request_options,
        )
