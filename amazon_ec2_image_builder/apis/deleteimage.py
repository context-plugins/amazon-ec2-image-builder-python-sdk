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
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_image_error import DeleteImageErrorBody, delete_image_error_mapper
from ..models.delete_image_response import DeleteImageResponse
from ..server.server import Server


class Deleteimage:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeleteimageWithRawResponse(client, server, auth)

    def delete_image(
        self, image_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteImageResponse:
        """Deletes an Image Builder image resource. This does not delete any EC2 AMIs or ECR container images that are
        created during the image build process. You must clean those up separately, using the appropriate Amazon EC2 or
        Amazon ECR console actions, or API or CLI commands. The request fails with ResourceDependencyException if the
        image is shared with other accounts, or if other resources depend on it. It also fails while the image build is
        still running. Cancel an in-progress build with CancelImageCreation before you delete the image. To deregister
        an EC2 Linux AMI, see Deregister your Linux AMI in the Amazon EC2 User Guide . To deregister an EC2 Windows AMI,
        see Deregister your Windows AMI in the Amazon EC2 Windows Guide . To delete a container image from Amazon ECR,
        see Deleting an image in the Amazon ECR User Guide.

        Args:
            image_build_version_arn: The Amazon Resource Name (ARN) of the Image Builder image resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException;
                ResourceDependencyException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.delete_image(image_build_version_arn, request_options=request_options))

    @property
    def with_raw_response(self) -> DeleteimageWithRawResponse:
        return self._with_raw_response


class AsyncDeleteimage:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeleteimageWithRawResponse(client, server, auth)

    async def delete_image(
        self, image_build_version_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteImageResponse:
        """Deletes an Image Builder image resource. This does not delete any EC2 AMIs or ECR container images that are
        created during the image build process. You must clean those up separately, using the appropriate Amazon EC2 or
        Amazon ECR console actions, or API or CLI commands. The request fails with ResourceDependencyException if the
        image is shared with other accounts, or if other resources depend on it. It also fails while the image build is
        still running. Cancel an in-progress build with CancelImageCreation before you delete the image. To deregister
        an EC2 Linux AMI, see Deregister your Linux AMI in the Amazon EC2 User Guide . To deregister an EC2 Windows AMI,
        see Deregister your Windows AMI in the Amazon EC2 Windows Guide . To delete a container image from Amazon ECR,
        see Deleting an image in the Amazon ECR User Guide.

        Args:
            image_build_version_arn: The Amazon Resource Name (ARN) of the Image Builder image resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CallRateLimitExceededException ClientException; InvalidRequestException;
                ResourceDependencyException ForbiddenException ServiceException ServiceUnavailableException ``error`` is
                ``ClientException | ForbiddenException | CallRateLimitExceededException | ServiceException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_image(image_build_version_arn, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDeleteimageWithRawResponse:
        return self._with_raw_response


class DeleteimageWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_image(
        self, image_build_version_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteImageResponse, DeleteImageErrorBody]:
        """Deletes an Image Builder image resource. This does not delete any EC2 AMIs or ECR container images that are
        created during the image build process. You must clean those up separately, using the appropriate Amazon EC2 or
        Amazon ECR console actions, or API or CLI commands. The request fails with ResourceDependencyException if the
        image is shared with other accounts, or if other resources depend on it. It also fails while the image build is
        still running. Cancel an in-progress build with CancelImageCreation before you delete the image. To deregister
        an EC2 Linux AMI, see Deregister your Linux AMI in the Amazon EC2 User Guide . To deregister an EC2 Windows AMI,
        see Deregister your Windows AMI in the Amazon EC2 Windows Guide . To delete a container image from Amazon ECR,
        see Deleting an image in the Amazon ECR User Guide.

        Args:
            image_build_version_arn: The Amazon Resource Name (ARN) of the Image Builder image resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/DeleteImage"),
            query_params=[param[str]("imageBuildVersionArn", image_build_version_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteImageResponse],
            error_mapper=delete_image_error_mapper,
            request_options=request_options,
        )


class AsyncDeleteimageWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_image(
        self, image_build_version_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteImageResponse, DeleteImageErrorBody]:
        """Deletes an Image Builder image resource. This does not delete any EC2 AMIs or ECR container images that are
        created during the image build process. You must clean those up separately, using the appropriate Amazon EC2 or
        Amazon ECR console actions, or API or CLI commands. The request fails with ResourceDependencyException if the
        image is shared with other accounts, or if other resources depend on it. It also fails while the image build is
        still running. Cancel an in-progress build with CancelImageCreation before you delete the image. To deregister
        an EC2 Linux AMI, see Deregister your Linux AMI in the Amazon EC2 User Guide . To deregister an EC2 Windows AMI,
        see Deregister your Windows AMI in the Amazon EC2 Windows Guide . To delete a container image from Amazon ECR,
        see Deleting an image in the Amazon ECR User Guide.

        Args:
            image_build_version_arn: The Amazon Resource Name (ARN) of the Image Builder image resource to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/DeleteImage"),
            query_params=[param[str]("imageBuildVersionArn", image_build_version_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteImageResponse],
            error_mapper=delete_image_error_mapper,
            request_options=request_options,
        )
