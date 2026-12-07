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
from ..errors.list_image_scan_findings_error import (
    ListImageScanFindingsErrorBody,
    list_image_scan_findings_error_mapper,
)
from ..models.list_image_scan_findings_request import ListImageScanFindingsRequest, ListImageScanFindingsRequestDict
from ..models.list_image_scan_findings_response import ListImageScanFindingsResponse
from ..server.server import Server


class Listimagescanfindings:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListimagescanfindingsWithRawResponse(client, server, auth)

    def list_image_scan_findings(
        self,
        *,
        body: ListImageScanFindingsRequest | ListImageScanFindingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListImageScanFindingsResponse:
        """Returns a list of image scan findings for your account. Amazon Inspector generates the findings when it scans
        images that have scanning enabled.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidPaginationTokenException;
                InvalidRequestException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.list_image_scan_findings(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListimagescanfindingsWithRawResponse:
        return self._with_raw_response


class AsyncListimagescanfindings:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListimagescanfindingsWithRawResponse(client, server, auth)

    async def list_image_scan_findings(
        self,
        *,
        body: ListImageScanFindingsRequest | ListImageScanFindingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListImageScanFindingsResponse:
        """Returns a list of image scan findings for your account. Amazon Inspector generates the findings when it scans
        images that have scanning enabled.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidPaginationTokenException;
                InvalidRequestException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_image_scan_findings(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncListimagescanfindingsWithRawResponse:
        return self._with_raw_response


class ListimagescanfindingsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_image_scan_findings(
        self,
        *,
        body: ListImageScanFindingsRequest | ListImageScanFindingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImageScanFindingsResponse, ListImageScanFindingsErrorBody]:
        """Returns a list of image scan findings for your account. Amazon Inspector generates the findings when it scans
        images that have scanning enabled.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListImageScanFindings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListImageScanFindingsRequest | ListImageScanFindingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListImageScanFindingsResponse],
            error_mapper=list_image_scan_findings_error_mapper,
            request_options=request_options,
        )


class AsyncListimagescanfindingsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_image_scan_findings(
        self,
        *,
        body: ListImageScanFindingsRequest | ListImageScanFindingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImageScanFindingsResponse, ListImageScanFindingsErrorBody]:
        """Returns a list of image scan findings for your account. Amazon Inspector generates the findings when it scans
        images that have scanning enabled.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListImageScanFindings"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListImageScanFindingsRequest | ListImageScanFindingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListImageScanFindingsResponse],
            error_mapper=list_image_scan_findings_error_mapper,
            request_options=request_options,
        )
