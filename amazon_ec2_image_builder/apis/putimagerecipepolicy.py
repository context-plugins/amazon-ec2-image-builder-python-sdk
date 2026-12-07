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
from ..errors.put_image_recipe_policy_error import PutImageRecipePolicyErrorBody, put_image_recipe_policy_error_mapper
from ..models.put_image_recipe_policy_request import PutImageRecipePolicyRequest, PutImageRecipePolicyRequestDict
from ..models.put_image_recipe_policy_response import PutImageRecipePolicyResponse
from ..server.server import Server


class Putimagerecipepolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PutimagerecipepolicyWithRawResponse(client, server, auth)

    def put_image_recipe_policy(
        self,
        *,
        body: PutImageRecipePolicyRequest | PutImageRecipePolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutImageRecipePolicyResponse:
        """Applies a policy to an image recipe. The preferred way to share resources is with the RAM API
        CreateResourceShare. If you use the PutImageRecipePolicy operation instead, you must also call the RAM API
        PromoteResourceShareCreatedFromPolicy. Otherwise, the resource isn't visible to the principals that it's shared
        with.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidParameterValueException;
                InvalidRequestException ForbiddenException ResourceNotFoundException ServiceException
                ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                ResourceNotFoundException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.put_image_recipe_policy(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> PutimagerecipepolicyWithRawResponse:
        return self._with_raw_response


class AsyncPutimagerecipepolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPutimagerecipepolicyWithRawResponse(client, server, auth)

    async def put_image_recipe_policy(
        self,
        *,
        body: PutImageRecipePolicyRequest | PutImageRecipePolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutImageRecipePolicyResponse:
        """Applies a policy to an image recipe. The preferred way to share resources is with the RAM API
        CreateResourceShare. If you use the PutImageRecipePolicy operation instead, you must also call the RAM API
        PromoteResourceShareCreatedFromPolicy. Otherwise, the resource isn't visible to the principals that it's shared
        with.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidParameterValueException;
                InvalidRequestException ForbiddenException ResourceNotFoundException ServiceException
                ServiceUnavailableException ``error`` is ``ClientException | ForbiddenException |
                ResourceNotFoundException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.put_image_recipe_policy(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPutimagerecipepolicyWithRawResponse:
        return self._with_raw_response


class PutimagerecipepolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def put_image_recipe_policy(
        self,
        *,
        body: PutImageRecipePolicyRequest | PutImageRecipePolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutImageRecipePolicyResponse, PutImageRecipePolicyErrorBody]:
        """Applies a policy to an image recipe. The preferred way to share resources is with the RAM API
        CreateResourceShare. If you use the PutImageRecipePolicy operation instead, you must also call the RAM API
        PromoteResourceShareCreatedFromPolicy. Otherwise, the resource isn't visible to the principals that it's shared
        with.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/PutImageRecipePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutImageRecipePolicyRequest | PutImageRecipePolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutImageRecipePolicyResponse],
            error_mapper=put_image_recipe_policy_error_mapper,
            request_options=request_options,
        )


class AsyncPutimagerecipepolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def put_image_recipe_policy(
        self,
        *,
        body: PutImageRecipePolicyRequest | PutImageRecipePolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutImageRecipePolicyResponse, PutImageRecipePolicyErrorBody]:
        """Applies a policy to an image recipe. The preferred way to share resources is with the RAM API
        CreateResourceShare. If you use the PutImageRecipePolicy operation instead, you must also call the RAM API
        PromoteResourceShareCreatedFromPolicy. Otherwise, the resource isn't visible to the principals that it's shared
        with.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/PutImageRecipePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutImageRecipePolicyRequest | PutImageRecipePolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutImageRecipePolicyResponse],
            error_mapper=put_image_recipe_policy_error_mapper,
            request_options=request_options,
        )
