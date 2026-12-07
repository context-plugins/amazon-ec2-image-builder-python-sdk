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
from ..errors.get_image_recipe_error import GetImageRecipeErrorBody, get_image_recipe_error_mapper
from ..models.get_image_recipe_response import GetImageRecipeResponse
from ..server.server import Server


class Getimagerecipe:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetimagerecipeWithRawResponse(client, server, auth)

    def get_image_recipe(
        self, image_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetImageRecipeResponse:
        """Retrieves an image recipe.

        Args:
            image_recipe_arn: The Amazon Resource Name (ARN) of the image recipe that you want to retrieve. You can use
                the x wildcard in trailing version positions to retrieve the latest matching version, for example x.x.x
                or 1.x.x.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.get_image_recipe(image_recipe_arn, request_options=request_options))

    @property
    def with_raw_response(self) -> GetimagerecipeWithRawResponse:
        return self._with_raw_response


class AsyncGetimagerecipe:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetimagerecipeWithRawResponse(client, server, auth)

    async def get_image_recipe(
        self, image_recipe_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetImageRecipeResponse:
        """Retrieves an image recipe.

        Args:
            image_recipe_arn: The Amazon Resource Name (ARN) of the image recipe that you want to retrieve. You can use
                the x wildcard in trailing version positions to retrieve the latest matching version, for example x.x.x
                or 1.x.x.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException ForbiddenException
                ServiceException ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.get_image_recipe(image_recipe_arn, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncGetimagerecipeWithRawResponse:
        return self._with_raw_response


class GetimagerecipeWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_image_recipe(
        self, image_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetImageRecipeResponse, GetImageRecipeErrorBody]:
        """Retrieves an image recipe.

        Args:
            image_recipe_arn: The Amazon Resource Name (ARN) of the image recipe that you want to retrieve. You can use
                the x wildcard in trailing version positions to retrieve the latest matching version, for example x.x.x
                or 1.x.x.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetImageRecipe"),
            query_params=[param[str]("imageRecipeArn", image_recipe_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetImageRecipeResponse],
            error_mapper=get_image_recipe_error_mapper,
            request_options=request_options,
        )


class AsyncGetimagerecipeWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_image_recipe(
        self, image_recipe_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetImageRecipeResponse, GetImageRecipeErrorBody]:
        """Retrieves an image recipe.

        Args:
            image_recipe_arn: The Amazon Resource Name (ARN) of the image recipe that you want to retrieve. You can use
                the x wildcard in trailing version positions to retrieve the latest matching version, for example x.x.x
                or 1.x.x.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetImageRecipe"),
            query_params=[param[str]("imageRecipeArn", image_recipe_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetImageRecipeResponse],
            error_mapper=get_image_recipe_error_mapper,
            request_options=request_options,
        )
