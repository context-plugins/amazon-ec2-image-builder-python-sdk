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
from ..errors.import_component_error import ImportComponentErrorBody, import_component_error_mapper
from ..models.import_component_request import ImportComponentRequest, ImportComponentRequestDict
from ..models.import_component_response import ImportComponentResponse
from ..server.server import Server


class Importcomponent:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ImportcomponentWithRawResponse(client, server, auth)

    def import_component(
        self,
        *,
        body: ImportComponentRequest | ImportComponentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ImportComponentResponse:
        """Imports a component and transforms its data into a component document. For the SHELL format, Image Builder
        wraps your script in a component document with a single step that runs the script.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidParameterCombinationException; InvalidRequestException; InvalidVersionNumberException;
                ResourceInUseException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.import_component(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ImportcomponentWithRawResponse:
        return self._with_raw_response


class AsyncImportcomponent:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncImportcomponentWithRawResponse(client, server, auth)

    async def import_component(
        self,
        *,
        body: ImportComponentRequest | ImportComponentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ImportComponentResponse:
        """Imports a component and transforms its data into a component document. For the SHELL format, Image Builder
        wraps your script in a component document with a single step that runs the script.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; IdempotentParameterMismatchException;
                InvalidParameterCombinationException; InvalidRequestException; InvalidVersionNumberException;
                ResourceInUseException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.import_component(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncImportcomponentWithRawResponse:
        return self._with_raw_response


class ImportcomponentWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def import_component(
        self,
        *,
        body: ImportComponentRequest | ImportComponentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ImportComponentResponse, ImportComponentErrorBody]:
        """Imports a component and transforms its data into a component document. For the SHELL format, Image Builder
        wraps your script in a component document with a single step that runs the script.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ImportComponent"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ImportComponentRequest | ImportComponentRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ImportComponentResponse],
            error_mapper=import_component_error_mapper,
            request_options=request_options,
        )


class AsyncImportcomponentWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def import_component(
        self,
        *,
        body: ImportComponentRequest | ImportComponentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ImportComponentResponse, ImportComponentErrorBody]:
        """Imports a component and transforms its data into a component document. For the SHELL format, Image Builder
        wraps your script in a component document with a single step that runs the script.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ImportComponent"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ImportComponentRequest | ImportComponentRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ImportComponentResponse],
            error_mapper=import_component_error_mapper,
            request_options=request_options,
        )
