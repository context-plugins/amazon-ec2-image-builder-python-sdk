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
from ..errors.put_container_recipe_policy_error import (
    PutContainerRecipePolicyErrorBody,
    put_container_recipe_policy_error_mapper,
)
from ..models.put_container_recipe_policy_request import (
    PutContainerRecipePolicyRequest,
    PutContainerRecipePolicyRequestDict,
)
from ..models.put_container_recipe_policy_response import PutContainerRecipePolicyResponse
from ..server.server import Server


class Putcontainerrecipepolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PutcontainerrecipepolicyWithRawResponse(client, server, auth)

    def put_container_recipe_policy(
        self,
        *,
        body: PutContainerRecipePolicyRequest | PutContainerRecipePolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutContainerRecipePolicyResponse:
        """Applies a policy to a container recipe. The preferred way to share resources is with the RAM API
        CreateResourceShare. If you use the PutContainerRecipePolicy operation instead, you must also call the RAM API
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
        return unwrap(self._with_raw_response.put_container_recipe_policy(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> PutcontainerrecipepolicyWithRawResponse:
        return self._with_raw_response


class AsyncPutcontainerrecipepolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPutcontainerrecipepolicyWithRawResponse(client, server, auth)

    async def put_container_recipe_policy(
        self,
        *,
        body: PutContainerRecipePolicyRequest | PutContainerRecipePolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutContainerRecipePolicyResponse:
        """Applies a policy to a container recipe. The preferred way to share resources is with the RAM API
        CreateResourceShare. If you use the PutContainerRecipePolicy operation instead, you must also call the RAM API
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
        return unwrap(
            await self._with_raw_response.put_container_recipe_policy(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncPutcontainerrecipepolicyWithRawResponse:
        return self._with_raw_response


class PutcontainerrecipepolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def put_container_recipe_policy(
        self,
        *,
        body: PutContainerRecipePolicyRequest | PutContainerRecipePolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutContainerRecipePolicyResponse, PutContainerRecipePolicyErrorBody]:
        """Applies a policy to a container recipe. The preferred way to share resources is with the RAM API
        CreateResourceShare. If you use the PutContainerRecipePolicy operation instead, you must also call the RAM API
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
            url_template=self._server.default("/PutContainerRecipePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutContainerRecipePolicyRequest | PutContainerRecipePolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutContainerRecipePolicyResponse],
            error_mapper=put_container_recipe_policy_error_mapper,
            request_options=request_options,
        )


class AsyncPutcontainerrecipepolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def put_container_recipe_policy(
        self,
        *,
        body: PutContainerRecipePolicyRequest | PutContainerRecipePolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutContainerRecipePolicyResponse, PutContainerRecipePolicyErrorBody]:
        """Applies a policy to a container recipe. The preferred way to share resources is with the RAM API
        CreateResourceShare. If you use the PutContainerRecipePolicy operation instead, you must also call the RAM API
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
            url_template=self._server.default("/PutContainerRecipePolicy"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutContainerRecipePolicyRequest | PutContainerRecipePolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutContainerRecipePolicyResponse],
            error_mapper=put_container_recipe_policy_error_mapper,
            request_options=request_options,
        )
