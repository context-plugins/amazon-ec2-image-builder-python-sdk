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
from ..errors.import_vm_image_error import ImportVmImageErrorBody, import_vm_image_error_mapper
from ..models.import_vm_image_request import ImportVmImageRequest, ImportVmImageRequestDict
from ..models.import_vm_image_response import ImportVmImageResponse
from ..server.server import Server


class Importvmimage:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ImportvmimageWithRawResponse(client, server, auth)

    def import_vm_image(
        self,
        *,
        body: ImportVmImageRequest | ImportVmImageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ImportVmImageResponse:
        """Creates an Image Builder image resource from an Amazon EC2 VM import task. The response returns as soon as
        Image Builder creates the image resource in the PENDING state. Image Builder then monitors the import task
        asynchronously. When the task completes, Image Builder records the AMI that it produced as the new image's
        output resource and marks the image AVAILABLE. You can then use the imported image as the base image for your
        recipes. To create the VM import task, use the Amazon EC2 API ImportImage operation, or the import-image CLI
        command.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException ServiceException ServiceUnavailableException ``error`` is ``ClientException |
                ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.import_vm_image(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ImportvmimageWithRawResponse:
        return self._with_raw_response


class AsyncImportvmimage:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncImportvmimageWithRawResponse(client, server, auth)

    async def import_vm_image(
        self,
        *,
        body: ImportVmImageRequest | ImportVmImageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ImportVmImageResponse:
        """Creates an Image Builder image resource from an Amazon EC2 VM import task. The response returns as soon as
        Image Builder creates the image resource in the PENDING state. Image Builder then monitors the import task
        asynchronously. When the task completes, Image Builder records the AMI that it produced as the new image's
        output resource and marks the image AVAILABLE. You can then use the imported image as the base image for your
        recipes. To create the VM import task, use the Amazon EC2 API ImportImage operation, or the import-image CLI
        command.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientException ServiceException ServiceUnavailableException ``error`` is ``ClientException |
                ServiceException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.import_vm_image(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncImportvmimageWithRawResponse:
        return self._with_raw_response


class ImportvmimageWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def import_vm_image(
        self,
        *,
        body: ImportVmImageRequest | ImportVmImageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ImportVmImageResponse, ImportVmImageErrorBody]:
        """Creates an Image Builder image resource from an Amazon EC2 VM import task. The response returns as soon as
        Image Builder creates the image resource in the PENDING state. Image Builder then monitors the import task
        asynchronously. When the task completes, Image Builder records the AMI that it produced as the new image's
        output resource and marks the image AVAILABLE. You can then use the imported image as the base image for your
        recipes. To create the VM import task, use the Amazon EC2 API ImportImage operation, or the import-image CLI
        command.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ImportVmImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ImportVmImageRequest | ImportVmImageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ImportVmImageResponse],
            error_mapper=import_vm_image_error_mapper,
            request_options=request_options,
        )


class AsyncImportvmimageWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def import_vm_image(
        self,
        *,
        body: ImportVmImageRequest | ImportVmImageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ImportVmImageResponse, ImportVmImageErrorBody]:
        """Creates an Image Builder image resource from an Amazon EC2 VM import task. The response returns as soon as
        Image Builder creates the image resource in the PENDING state. Image Builder then monitors the import task
        asynchronously. When the task completes, Image Builder records the AMI that it produced as the new image's
        output resource and marks the image AVAILABLE. You can then use the imported image as the base image for your
        recipes. To create the VM import task, use the Amazon EC2 API ImportImage operation, or the import-image CLI
        command.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ImportVmImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ImportVmImageRequest | ImportVmImageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ImportVmImageResponse],
            error_mapper=import_vm_image_error_mapper,
            request_options=request_options,
        )
