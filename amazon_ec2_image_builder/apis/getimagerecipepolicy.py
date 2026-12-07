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
from ..errors.get_image_recipe_policy_error import GetImageRecipePolicyErrorBody, get_image_recipe_policy_error_mapper
from ..models.get_image_recipe_policy_response import GetImageRecipePolicyResponse
from ..server.server import Server


class Getimagerecipepolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetimagerecipepolicyWithRawResponse(client, server, auth)

    def get_image_recipe_policy(
        self, image_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetImageRecipePolicyResponse:
        """Retrieves an image recipe policy.

        Args:
            image_recipe_arn: The Amazon Resource Name (ARN) of the image recipe whose policy you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ForbiddenException InvalidRequestException
                ResourceNotFoundException ServiceException ServiceUnavailableException ``error`` is
                ``InvalidRequestException | ForbiddenException | ResourceNotFoundException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.get_image_recipe_policy(image_recipe_arn, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> GetimagerecipepolicyWithRawResponse:
        return self._with_raw_response


class AsyncGetimagerecipepolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetimagerecipepolicyWithRawResponse(client, server, auth)

    async def get_image_recipe_policy(
        self, image_recipe_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetImageRecipePolicyResponse:
        """Retrieves an image recipe policy.

        Args:
            image_recipe_arn: The Amazon Resource Name (ARN) of the image recipe whose policy you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ForbiddenException InvalidRequestException
                ResourceNotFoundException ServiceException ServiceUnavailableException ``error`` is
                ``InvalidRequestException | ForbiddenException | ResourceNotFoundException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_image_recipe_policy(image_recipe_arn, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncGetimagerecipepolicyWithRawResponse:
        return self._with_raw_response


class GetimagerecipepolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_image_recipe_policy(
        self, image_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetImageRecipePolicyResponse, GetImageRecipePolicyErrorBody]:
        """Retrieves an image recipe policy.

        Args:
            image_recipe_arn: The Amazon Resource Name (ARN) of the image recipe whose policy you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetImageRecipePolicy"),
            query_params=[param[str]("imageRecipeArn", image_recipe_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetImageRecipePolicyResponse],
            error_mapper=get_image_recipe_policy_error_mapper,
            request_options=request_options,
        )


class AsyncGetimagerecipepolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_image_recipe_policy(
        self, image_recipe_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetImageRecipePolicyResponse, GetImageRecipePolicyErrorBody]:
        """Retrieves an image recipe policy.

        Args:
            image_recipe_arn: The Amazon Resource Name (ARN) of the image recipe whose policy you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetImageRecipePolicy"),
            query_params=[param[str]("imageRecipeArn", image_recipe_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetImageRecipePolicyResponse],
            error_mapper=get_image_recipe_policy_error_mapper,
            request_options=request_options,
        )
