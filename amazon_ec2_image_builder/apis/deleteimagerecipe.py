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
from ..errors.delete_image_recipe_error import DeleteImageRecipeErrorBody, delete_image_recipe_error_mapper
from ..models.delete_image_recipe_response import DeleteImageRecipeResponse
from ..server.server import Server


class Deleteimagerecipe:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeleteimagerecipeWithRawResponse(client, server, auth)

    def delete_image_recipe(
        self, image_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteImageRecipeResponse:
        """Deletes an image recipe.

        Args:
            image_recipe_arn: The Amazon Resource Name (ARN) of the image recipe to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException;
                ResourceDependencyException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.delete_image_recipe(image_recipe_arn, request_options=request_options))

    @property
    def with_raw_response(self) -> DeleteimagerecipeWithRawResponse:
        return self._with_raw_response


class AsyncDeleteimagerecipe:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeleteimagerecipeWithRawResponse(client, server, auth)

    async def delete_image_recipe(
        self, image_recipe_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteImageRecipeResponse:
        """Deletes an image recipe.

        Args:
            image_recipe_arn: The Amazon Resource Name (ARN) of the image recipe to delete.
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
            await self._with_raw_response.delete_image_recipe(image_recipe_arn, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDeleteimagerecipeWithRawResponse:
        return self._with_raw_response


class DeleteimagerecipeWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_image_recipe(
        self, image_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteImageRecipeResponse, DeleteImageRecipeErrorBody]:
        """Deletes an image recipe.

        Args:
            image_recipe_arn: The Amazon Resource Name (ARN) of the image recipe to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/DeleteImageRecipe"),
            query_params=[param[str]("imageRecipeArn", image_recipe_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteImageRecipeResponse],
            error_mapper=delete_image_recipe_error_mapper,
            request_options=request_options,
        )


class AsyncDeleteimagerecipeWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_image_recipe(
        self, image_recipe_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteImageRecipeResponse, DeleteImageRecipeErrorBody]:
        """Deletes an image recipe.

        Args:
            image_recipe_arn: The Amazon Resource Name (ARN) of the image recipe to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/DeleteImageRecipe"),
            query_params=[param[str]("imageRecipeArn", image_recipe_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteImageRecipeResponse],
            error_mapper=delete_image_recipe_error_mapper,
            request_options=request_options,
        )
