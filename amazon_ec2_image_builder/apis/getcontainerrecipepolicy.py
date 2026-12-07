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
from ..errors.get_container_recipe_policy_error import (
    GetContainerRecipePolicyErrorBody,
    get_container_recipe_policy_error_mapper,
)
from ..models.get_container_recipe_policy_response import GetContainerRecipePolicyResponse
from ..server.server import Server


class Getcontainerrecipepolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetcontainerrecipepolicyWithRawResponse(client, server, auth)

    def get_container_recipe_policy(
        self, container_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetContainerRecipePolicyResponse:
        """Retrieves the policy for a container recipe.

        Args:
            container_recipe_arn: The Amazon Resource Name (ARN) of the container recipe for the policy being requested.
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
            self._with_raw_response.get_container_recipe_policy(container_recipe_arn, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> GetcontainerrecipepolicyWithRawResponse:
        return self._with_raw_response


class AsyncGetcontainerrecipepolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetcontainerrecipepolicyWithRawResponse(client, server, auth)

    async def get_container_recipe_policy(
        self, container_recipe_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetContainerRecipePolicyResponse:
        """Retrieves the policy for a container recipe.

        Args:
            container_recipe_arn: The Amazon Resource Name (ARN) of the container recipe for the policy being requested.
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
            await self._with_raw_response.get_container_recipe_policy(
                container_recipe_arn, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncGetcontainerrecipepolicyWithRawResponse:
        return self._with_raw_response


class GetcontainerrecipepolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_container_recipe_policy(
        self, container_recipe_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetContainerRecipePolicyResponse, GetContainerRecipePolicyErrorBody]:
        """Retrieves the policy for a container recipe.

        Args:
            container_recipe_arn: The Amazon Resource Name (ARN) of the container recipe for the policy being requested.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetContainerRecipePolicy"),
            query_params=[param[str]("containerRecipeArn", container_recipe_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetContainerRecipePolicyResponse],
            error_mapper=get_container_recipe_policy_error_mapper,
            request_options=request_options,
        )


class AsyncGetcontainerrecipepolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_container_recipe_policy(
        self, container_recipe_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetContainerRecipePolicyResponse, GetContainerRecipePolicyErrorBody]:
        """Retrieves the policy for a container recipe.

        Args:
            container_recipe_arn: The Amazon Resource Name (ARN) of the container recipe for the policy being requested.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/GetContainerRecipePolicy"),
            query_params=[param[str]("containerRecipeArn", container_recipe_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetContainerRecipePolicyResponse],
            error_mapper=get_container_recipe_policy_error_mapper,
            request_options=request_options,
        )
