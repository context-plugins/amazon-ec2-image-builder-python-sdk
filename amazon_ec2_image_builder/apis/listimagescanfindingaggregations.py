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
from ..errors.list_image_scan_finding_aggregations_error import (
    ListImageScanFindingAggregationsErrorBody,
    list_image_scan_finding_aggregations_error_mapper,
)
from ..models.list_image_scan_finding_aggregations_request import (
    ListImageScanFindingAggregationsRequest,
    ListImageScanFindingAggregationsRequestDict,
)
from ..models.list_image_scan_finding_aggregations_response import ListImageScanFindingAggregationsResponse
from ..server.server import Server


class Listimagescanfindingaggregations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListimagescanfindingaggregationsWithRawResponse(client, server, auth)

    def list_image_scan_finding_aggregations(
        self,
        *,
        body: ListImageScanFindingAggregationsRequest | ListImageScanFindingAggregationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListImageScanFindingAggregationsResponse:
        """Returns a list of image scan aggregations for your account. You can filter by the type of key that Image
        Builder uses to group results. For example, if you want to get a list of findings by severity level for one of
        your pipelines, you might specify your pipeline with the imagePipelineArn filter. If you don't specify a filter,
        Image Builder returns an aggregation for your account. To streamline results, you can use the following filters
        in your request: imageBuildVersionArn imagePipelineArn vulnerabilityId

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
            self._with_raw_response.list_image_scan_finding_aggregations(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ListimagescanfindingaggregationsWithRawResponse:
        return self._with_raw_response


class AsyncListimagescanfindingaggregations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListimagescanfindingaggregationsWithRawResponse(client, server, auth)

    async def list_image_scan_finding_aggregations(
        self,
        *,
        body: ListImageScanFindingAggregationsRequest | ListImageScanFindingAggregationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListImageScanFindingAggregationsResponse:
        """Returns a list of image scan aggregations for your account. You can filter by the type of key that Image
        Builder uses to group results. For example, if you want to get a list of findings by severity level for one of
        your pipelines, you might specify your pipeline with the imagePipelineArn filter. If you don't specify a filter,
        Image Builder returns an aggregation for your account. To streamline results, you can use the following filters
        in your request: imageBuildVersionArn imagePipelineArn vulnerabilityId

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
            await self._with_raw_response.list_image_scan_finding_aggregations(
                body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncListimagescanfindingaggregationsWithRawResponse:
        return self._with_raw_response


class ListimagescanfindingaggregationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_image_scan_finding_aggregations(
        self,
        *,
        body: ListImageScanFindingAggregationsRequest | ListImageScanFindingAggregationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImageScanFindingAggregationsResponse, ListImageScanFindingAggregationsErrorBody]:
        """Returns a list of image scan aggregations for your account. You can filter by the type of key that Image
        Builder uses to group results. For example, if you want to get a list of findings by severity level for one of
        your pipelines, you might specify your pipeline with the imagePipelineArn filter. If you don't specify a filter,
        Image Builder returns an aggregation for your account. To streamline results, you can use the following filters
        in your request: imageBuildVersionArn imagePipelineArn vulnerabilityId

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListImageScanFindingAggregations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ListImageScanFindingAggregationsRequest | ListImageScanFindingAggregationsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListImageScanFindingAggregationsResponse],
            error_mapper=list_image_scan_finding_aggregations_error_mapper,
            request_options=request_options,
        )


class AsyncListimagescanfindingaggregationsWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def list_image_scan_finding_aggregations(
        self,
        *,
        body: ListImageScanFindingAggregationsRequest | ListImageScanFindingAggregationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImageScanFindingAggregationsResponse, ListImageScanFindingAggregationsErrorBody]:
        """Returns a list of image scan aggregations for your account. You can filter by the type of key that Image
        Builder uses to group results. For example, if you want to get a list of findings by severity level for one of
        your pipelines, you might specify your pipeline with the imagePipelineArn filter. If you don't specify a filter,
        Image Builder returns an aggregation for your account. To streamline results, you can use the following filters
        in your request: imageBuildVersionArn imagePipelineArn vulnerabilityId

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ListImageScanFindingAggregations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                ListImageScanFindingAggregationsRequest | ListImageScanFindingAggregationsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListImageScanFindingAggregationsResponse],
            error_mapper=list_image_scan_finding_aggregations_error_mapper,
            request_options=request_options,
        )
