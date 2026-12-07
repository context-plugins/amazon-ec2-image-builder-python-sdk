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
from ..errors.create_component_error import CreateComponentErrorBody, create_component_error_mapper
from ..models.create_component_request import CreateComponentRequest, CreateComponentRequestDict
from ..models.create_component_response import CreateComponentResponse
from ..server.server import Server


class Createcomponent:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CreatecomponentWithRawResponse(client, server, auth)

    def create_component(
        self,
        *,
        body: CreateComponentRequest | CreateComponentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateComponentResponse:
        """Creates a new component that can be used to build, validate, test, and assess your image. The component is
        based on a YAML document that you specify using exactly one of the following methods: Inline, using the data
        property in the request body. A URL that points to a YAML document file stored in Amazon S3, using the uri
        property in the request body. Image Builder determines the component type from the document. If the document
        contains a single phase named test, the component type is TEST. Otherwise, the component type is BUILD.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidParameterCombinationException; InvalidRequestException; InvalidVersionNumberException;
                ResourceInUseException DryRunOperationException ForbiddenException ServiceException
                ServiceQuotaExceededException ServiceUnavailableException ``error`` is ``ClientException |
                ServiceQuotaExceededException | ForbiddenException | DryRunOperationException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.create_component(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> CreatecomponentWithRawResponse:
        return self._with_raw_response


class AsyncCreatecomponent:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCreatecomponentWithRawResponse(client, server, auth)

    async def create_component(
        self,
        *,
        body: CreateComponentRequest | CreateComponentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateComponentResponse:
        """Creates a new component that can be used to build, validate, test, and assess your image. The component is
        based on a YAML document that you specify using exactly one of the following methods: Inline, using the data
        property in the request body. A URL that points to a YAML document file stored in Amazon S3, using the uri
        property in the request body. Image Builder determines the component type from the document. If the document
        contains a single phase named test, the component type is TEST. Otherwise, the component type is BUILD.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidParameterCombinationException; InvalidRequestException; InvalidVersionNumberException;
                ResourceInUseException DryRunOperationException ForbiddenException ServiceException
                ServiceQuotaExceededException ServiceUnavailableException ``error`` is ``ClientException |
                ServiceQuotaExceededException | ForbiddenException | DryRunOperationException |
                CallRateLimitExceededException | ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.create_component(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCreatecomponentWithRawResponse:
        return self._with_raw_response


class CreatecomponentWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_component(
        self,
        *,
        body: CreateComponentRequest | CreateComponentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateComponentResponse, CreateComponentErrorBody]:
        """Creates a new component that can be used to build, validate, test, and assess your image. The component is
        based on a YAML document that you specify using exactly one of the following methods: Inline, using the data
        property in the request body. A URL that points to a YAML document file stored in Amazon S3, using the uri
        property in the request body. Image Builder determines the component type from the document. If the document
        contains a single phase named test, the component type is TEST. Otherwise, the component type is BUILD.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/CreateComponent"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateComponentRequest | CreateComponentRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateComponentResponse],
            error_mapper=create_component_error_mapper,
            request_options=request_options,
        )


class AsyncCreatecomponentWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_component(
        self,
        *,
        body: CreateComponentRequest | CreateComponentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateComponentResponse, CreateComponentErrorBody]:
        """Creates a new component that can be used to build, validate, test, and assess your image. The component is
        based on a YAML document that you specify using exactly one of the following methods: Inline, using the data
        property in the request body. A URL that points to a YAML document file stored in Amazon S3, using the uri
        property in the request body. Image Builder determines the component type from the document. If the document
        contains a single phase named test, the component type is TEST. Otherwise, the component type is BUILD.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/CreateComponent"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateComponentRequest | CreateComponentRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateComponentResponse],
            error_mapper=create_component_error_mapper,
            request_options=request_options,
        )
