from __future__ import annotations

from typing import Any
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
from ..errors.batch_get_attached_file_metadata_error import (
    BatchGetAttachedFileMetadataErrorBody,
    batch_get_attached_file_metadata_error_mapper,
)
from ..errors.complete_attached_file_upload_error import (
    CompleteAttachedFileUploadErrorBody,
    complete_attached_file_upload_error_mapper,
)
from ..errors.delete_attached_file_error import DeleteAttachedFileErrorBody, delete_attached_file_error_mapper
from ..errors.get_attached_file_error import GetAttachedFileErrorBody, get_attached_file_error_mapper
from ..errors.start_attached_file_upload_error import (
    StartAttachedFileUploadErrorBody,
    start_attached_file_upload_error_mapper,
)
from ..models.attached_files_request import AttachedFilesRequest, AttachedFilesRequestDict
from ..models.attached_files_request_start_attached_file_upload import (
    AttachedFilesRequestStartAttachedFileUpload,
    AttachedFilesRequestStartAttachedFileUploadDict,
)
from ..models.batch_get_attached_file_metadata_response import BatchGetAttachedFileMetadataResponse
from ..models.enums.url_content_disposition import UrlContentDispositionOrStr
from ..models.get_attached_file_response import GetAttachedFileResponse
from ..models.start_attached_file_upload_response import StartAttachedFileUploadResponse
from ..server.server import Server


class AttachedFiles:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AttachedFilesWithRawResponse(client, server, auth)

    def batch_get_attached_file_metadata(
        self,
        instance_id: str,
        associated_resource_arn: str,
        *,
        body: AttachedFilesRequest | AttachedFilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetAttachedFileMetadataResponse:
        """Allows you to retrieve metadata about multiple attached files on an associated resource. Each attached file
        provided in the input list must be associated with the input AssociatedResourceArn.

        Args:
            instance_id: The unique identifier of the Connect instance.
            associated_resource_arn: The resource to which the attached file is (being) uploaded to. The supported
                resources are Cases, Email, and Task. This value must be a valid ARN.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_get_attached_file_metadata(
                instance_id, associated_resource_arn, body=body, request_options=request_options
            ),
        )

    def complete_attached_file_upload(
        self,
        instance_id: str,
        file_id: str,
        associated_resource_arn: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Allows you to confirm that the attached file has been uploaded using the pre-signed URL provided in the
        StartAttachedFileUpload API.

        Args:
            instance_id: The unique identifier of the Connect Customer instance.
            file_id: The unique identifier of the attached file resource.
            associated_resource_arn: The resource to which the attached file is (being) uploaded to. The supported
                resources are Cases, Email, and Task. This value must be a valid ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.complete_attached_file_upload(
                instance_id, file_id, associated_resource_arn, request_options=request_options
            ),
        )

    def delete_attached_file(
        self,
        instance_id: str,
        file_id: str,
        associated_resource_arn: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an attached file along with the underlying S3 Object. The attached file is permanently deleted if S3
        bucket versioning is not enabled.

        Args:
            instance_id: The unique identifier of the Connect instance.
            file_id: The unique identifier of the attached file resource.
            associated_resource_arn: The resource to which the attached file is (being) uploaded to. The supported
                resources are Cases, Email, and Task. This value must be a valid ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_attached_file(
                instance_id, file_id, associated_resource_arn, request_options=request_options
            ),
        )

    def get_attached_file(
        self,
        instance_id: str,
        file_id: str,
        associated_resource_arn: str,
        *,
        url_expiry_in_seconds: int | None = None,
        url_content_disposition: UrlContentDispositionOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetAttachedFileResponse:
        """Provides a pre-signed URL for download of an approved attached file. This API also returns metadata about the
        attached file. It will only return a downloadURL if the status of the attached file is APPROVED.

        Args:
            instance_id: The unique identifier of the Connect Customer instance.
            file_id: The unique identifier of the attached file resource.
            associated_resource_arn: The resource to which the attached file is (being) uploaded to. The supported
                resources are Cases, Email, and Task. This value must be a valid ARN.
            url_expiry_in_seconds: Optional override for the expiry of the pre-signed S3 URL in seconds. The default
                value is 300.
            url_content_disposition: Specifies how a browser handles the file at the pre-signed URL. The valid values
                are the following: INLINE Displays the file in the browser. ATTACHMENT Downloads the file. This is the
                default.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.get_attached_file(
                instance_id,
                file_id,
                associated_resource_arn,
                url_expiry_in_seconds=url_expiry_in_seconds,
                url_content_disposition=url_content_disposition,
                request_options=request_options,
            ),
        )

    def start_attached_file_upload(
        self,
        instance_id: str,
        associated_resource_arn: str,
        *,
        body: (
            AttachedFilesRequestStartAttachedFileUpload | AttachedFilesRequestStartAttachedFileUploadDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartAttachedFileUploadResponse:
        """Provides a pre-signed Amazon S3 URL in response for uploading your content. You may only use this API to
        upload attachments to a Connect Customer Case, Connect Customer Email, or Connect Customer Task.

        Args:
            instance_id: The unique identifier of the Connect Customer instance.
            associated_resource_arn: The resource to which the attached file is (being) uploaded to. The supported
                resources are Cases, Email, and Task. This value must be a valid ARN.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceConflictException
                ServiceQuotaExceededException ThrottlingException ``error`` is ``InvalidRequestException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceConflictException | ThrottlingException
                | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.start_attached_file_upload(
                instance_id, associated_resource_arn, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AttachedFilesWithRawResponse:
        return self._with_raw_response


class AsyncAttachedFiles:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAttachedFilesWithRawResponse(client, server, auth)

    async def batch_get_attached_file_metadata(
        self,
        instance_id: str,
        associated_resource_arn: str,
        *,
        body: AttachedFilesRequest | AttachedFilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetAttachedFileMetadataResponse:
        """Allows you to retrieve metadata about multiple attached files on an associated resource. Each attached file
        provided in the input list must be associated with the input AssociatedResourceArn.

        Args:
            instance_id: The unique identifier of the Connect instance.
            associated_resource_arn: The resource to which the attached file is (being) uploaded to. The supported
                resources are Cases, Email, and Task. This value must be a valid ARN.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_attached_file_metadata(
                instance_id, associated_resource_arn, body=body, request_options=request_options
            ),
        )

    async def complete_attached_file_upload(
        self,
        instance_id: str,
        file_id: str,
        associated_resource_arn: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Allows you to confirm that the attached file has been uploaded using the pre-signed URL provided in the
        StartAttachedFileUpload API.

        Args:
            instance_id: The unique identifier of the Connect Customer instance.
            file_id: The unique identifier of the attached file resource.
            associated_resource_arn: The resource to which the attached file is (being) uploaded to. The supported
                resources are Cases, Email, and Task. This value must be a valid ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.complete_attached_file_upload(
                instance_id, file_id, associated_resource_arn, request_options=request_options
            ),
        )

    async def delete_attached_file(
        self,
        instance_id: str,
        file_id: str,
        associated_resource_arn: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an attached file along with the underlying S3 Object. The attached file is permanently deleted if S3
        bucket versioning is not enabled.

        Args:
            instance_id: The unique identifier of the Connect instance.
            file_id: The unique identifier of the attached file resource.
            associated_resource_arn: The resource to which the attached file is (being) uploaded to. The supported
                resources are Cases, Email, and Task. This value must be a valid ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_attached_file(
                instance_id, file_id, associated_resource_arn, request_options=request_options
            ),
        )

    async def get_attached_file(
        self,
        instance_id: str,
        file_id: str,
        associated_resource_arn: str,
        *,
        url_expiry_in_seconds: int | None = None,
        url_content_disposition: UrlContentDispositionOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetAttachedFileResponse:
        """Provides a pre-signed URL for download of an approved attached file. This API also returns metadata about the
        attached file. It will only return a downloadURL if the status of the attached file is APPROVED.

        Args:
            instance_id: The unique identifier of the Connect Customer instance.
            file_id: The unique identifier of the attached file resource.
            associated_resource_arn: The resource to which the attached file is (being) uploaded to. The supported
                resources are Cases, Email, and Task. This value must be a valid ARN.
            url_expiry_in_seconds: Optional override for the expiry of the pre-signed S3 URL in seconds. The default
                value is 300.
            url_content_disposition: Specifies how a browser handles the file at the pre-signed URL. The valid values
                are the following: INLINE Displays the file in the browser. ATTACHMENT Downloads the file. This is the
                default.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidRequestException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_attached_file(
                instance_id,
                file_id,
                associated_resource_arn,
                url_expiry_in_seconds=url_expiry_in_seconds,
                url_content_disposition=url_content_disposition,
                request_options=request_options,
            ),
        )

    async def start_attached_file_upload(
        self,
        instance_id: str,
        associated_resource_arn: str,
        *,
        body: (
            AttachedFilesRequestStartAttachedFileUpload | AttachedFilesRequestStartAttachedFileUploadDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartAttachedFileUploadResponse:
        """Provides a pre-signed Amazon S3 URL in response for uploading your content. You may only use this API to
        upload attachments to a Connect Customer Case, Connect Customer Email, or Connect Customer Task.

        Args:
            instance_id: The unique identifier of the Connect Customer instance.
            associated_resource_arn: The resource to which the attached file is (being) uploaded to. The supported
                resources are Cases, Email, and Task. This value must be a valid ARN.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidRequestException ResourceConflictException
                ServiceQuotaExceededException ThrottlingException ``error`` is ``InvalidRequestException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceConflictException | ThrottlingException
                | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_attached_file_upload(
                instance_id, associated_resource_arn, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAttachedFilesWithRawResponse:
        return self._with_raw_response


class AttachedFilesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_attached_file_metadata(
        self,
        instance_id: str,
        associated_resource_arn: str,
        *,
        body: AttachedFilesRequest | AttachedFilesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetAttachedFileMetadataResponse, BatchGetAttachedFileMetadataErrorBody]:
        """Allows you to retrieve metadata about multiple attached files on an associated resource. Each attached file
        provided in the input list must be associated with the input AssociatedResourceArn.

        Args:
            instance_id: The unique identifier of the Connect instance.
            associated_resource_arn: The resource to which the attached file is (being) uploaded to. The supported
                resources are Cases, Email, and Task. This value must be a valid ARN.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/attached-files/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str]("associatedResourceArn", associated_resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AttachedFilesRequest | AttachedFilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetAttachedFileMetadataResponse],
            error_mapper=batch_get_attached_file_metadata_error_mapper,
            request_options=request_options,
        )

    def complete_attached_file_upload(
        self,
        instance_id: str,
        file_id: str,
        associated_resource_arn: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CompleteAttachedFileUploadErrorBody]:
        """Allows you to confirm that the attached file has been uploaded using the pre-signed URL provided in the
        StartAttachedFileUpload API.

        Args:
            instance_id: The unique identifier of the Connect Customer instance.
            file_id: The unique identifier of the attached file resource.
            associated_resource_arn: The resource to which the attached file is (being) uploaded to. The supported
                resources are Cases, Email, and Task. This value must be a valid ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/attached-files/{InstanceId}/{FileId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("FileId", file_id)],
            query_params=[param[str]("associatedResourceArn", associated_resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=complete_attached_file_upload_error_mapper,
            request_options=request_options,
        )

    def delete_attached_file(
        self,
        instance_id: str,
        file_id: str,
        associated_resource_arn: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteAttachedFileErrorBody]:
        """Deletes an attached file along with the underlying S3 Object. The attached file is permanently deleted if S3
        bucket versioning is not enabled.

        Args:
            instance_id: The unique identifier of the Connect instance.
            file_id: The unique identifier of the attached file resource.
            associated_resource_arn: The resource to which the attached file is (being) uploaded to. The supported
                resources are Cases, Email, and Task. This value must be a valid ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/attached-files/{InstanceId}/{FileId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("FileId", file_id)],
            query_params=[param[str]("associatedResourceArn", associated_resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_attached_file_error_mapper,
            request_options=request_options,
        )

    def get_attached_file(
        self,
        instance_id: str,
        file_id: str,
        associated_resource_arn: str,
        *,
        url_expiry_in_seconds: int | None = None,
        url_content_disposition: UrlContentDispositionOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAttachedFileResponse, GetAttachedFileErrorBody]:
        """Provides a pre-signed URL for download of an approved attached file. This API also returns metadata about the
        attached file. It will only return a downloadURL if the status of the attached file is APPROVED.

        Args:
            instance_id: The unique identifier of the Connect Customer instance.
            file_id: The unique identifier of the attached file resource.
            associated_resource_arn: The resource to which the attached file is (being) uploaded to. The supported
                resources are Cases, Email, and Task. This value must be a valid ARN.
            url_expiry_in_seconds: Optional override for the expiry of the pre-signed S3 URL in seconds. The default
                value is 300.
            url_content_disposition: Specifies how a browser handles the file at the pre-signed URL. The valid values
                are the following: INLINE Displays the file in the browser. ATTACHMENT Downloads the file. This is the
                default.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/attached-files/{InstanceId}/{FileId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("FileId", file_id)],
            query_params=[
                param[str]("associatedResourceArn", associated_resource_arn),
                param[int | None]("urlExpiryInSeconds", url_expiry_in_seconds),
                param[UrlContentDispositionOrStr | None]("urlContentDisposition", url_content_disposition),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAttachedFileResponse],
            error_mapper=get_attached_file_error_mapper,
            request_options=request_options,
        )

    def start_attached_file_upload(
        self,
        instance_id: str,
        associated_resource_arn: str,
        *,
        body: (
            AttachedFilesRequestStartAttachedFileUpload | AttachedFilesRequestStartAttachedFileUploadDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartAttachedFileUploadResponse, StartAttachedFileUploadErrorBody]:
        """Provides a pre-signed Amazon S3 URL in response for uploading your content. You may only use this API to
        upload attachments to a Connect Customer Case, Connect Customer Email, or Connect Customer Task.

        Args:
            instance_id: The unique identifier of the Connect Customer instance.
            associated_resource_arn: The resource to which the attached file is (being) uploaded to. The supported
                resources are Cases, Email, and Task. This value must be a valid ARN.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/attached-files/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str]("associatedResourceArn", associated_resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AttachedFilesRequestStartAttachedFileUpload | AttachedFilesRequestStartAttachedFileUploadDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartAttachedFileUploadResponse],
            error_mapper=start_attached_file_upload_error_mapper,
            request_options=request_options,
        )


class AsyncAttachedFilesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_attached_file_metadata(
        self,
        instance_id: str,
        associated_resource_arn: str,
        *,
        body: AttachedFilesRequest | AttachedFilesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetAttachedFileMetadataResponse, BatchGetAttachedFileMetadataErrorBody]:
        """Allows you to retrieve metadata about multiple attached files on an associated resource. Each attached file
        provided in the input list must be associated with the input AssociatedResourceArn.

        Args:
            instance_id: The unique identifier of the Connect instance.
            associated_resource_arn: The resource to which the attached file is (being) uploaded to. The supported
                resources are Cases, Email, and Task. This value must be a valid ARN.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/attached-files/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str]("associatedResourceArn", associated_resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AttachedFilesRequest | AttachedFilesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetAttachedFileMetadataResponse],
            error_mapper=batch_get_attached_file_metadata_error_mapper,
            request_options=request_options,
        )

    async def complete_attached_file_upload(
        self,
        instance_id: str,
        file_id: str,
        associated_resource_arn: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CompleteAttachedFileUploadErrorBody]:
        """Allows you to confirm that the attached file has been uploaded using the pre-signed URL provided in the
        StartAttachedFileUpload API.

        Args:
            instance_id: The unique identifier of the Connect Customer instance.
            file_id: The unique identifier of the attached file resource.
            associated_resource_arn: The resource to which the attached file is (being) uploaded to. The supported
                resources are Cases, Email, and Task. This value must be a valid ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/attached-files/{InstanceId}/{FileId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("FileId", file_id)],
            query_params=[param[str]("associatedResourceArn", associated_resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=complete_attached_file_upload_error_mapper,
            request_options=request_options,
        )

    async def delete_attached_file(
        self,
        instance_id: str,
        file_id: str,
        associated_resource_arn: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteAttachedFileErrorBody]:
        """Deletes an attached file along with the underlying S3 Object. The attached file is permanently deleted if S3
        bucket versioning is not enabled.

        Args:
            instance_id: The unique identifier of the Connect instance.
            file_id: The unique identifier of the attached file resource.
            associated_resource_arn: The resource to which the attached file is (being) uploaded to. The supported
                resources are Cases, Email, and Task. This value must be a valid ARN.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/attached-files/{InstanceId}/{FileId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("FileId", file_id)],
            query_params=[param[str]("associatedResourceArn", associated_resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_attached_file_error_mapper,
            request_options=request_options,
        )

    async def get_attached_file(
        self,
        instance_id: str,
        file_id: str,
        associated_resource_arn: str,
        *,
        url_expiry_in_seconds: int | None = None,
        url_content_disposition: UrlContentDispositionOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetAttachedFileResponse, GetAttachedFileErrorBody]:
        """Provides a pre-signed URL for download of an approved attached file. This API also returns metadata about the
        attached file. It will only return a downloadURL if the status of the attached file is APPROVED.

        Args:
            instance_id: The unique identifier of the Connect Customer instance.
            file_id: The unique identifier of the attached file resource.
            associated_resource_arn: The resource to which the attached file is (being) uploaded to. The supported
                resources are Cases, Email, and Task. This value must be a valid ARN.
            url_expiry_in_seconds: Optional override for the expiry of the pre-signed S3 URL in seconds. The default
                value is 300.
            url_content_disposition: Specifies how a browser handles the file at the pre-signed URL. The valid values
                are the following: INLINE Displays the file in the browser. ATTACHMENT Downloads the file. This is the
                default.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/attached-files/{InstanceId}/{FileId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("FileId", file_id)],
            query_params=[
                param[str]("associatedResourceArn", associated_resource_arn),
                param[int | None]("urlExpiryInSeconds", url_expiry_in_seconds),
                param[UrlContentDispositionOrStr | None]("urlContentDisposition", url_content_disposition),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAttachedFileResponse],
            error_mapper=get_attached_file_error_mapper,
            request_options=request_options,
        )

    async def start_attached_file_upload(
        self,
        instance_id: str,
        associated_resource_arn: str,
        *,
        body: (
            AttachedFilesRequestStartAttachedFileUpload | AttachedFilesRequestStartAttachedFileUploadDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartAttachedFileUploadResponse, StartAttachedFileUploadErrorBody]:
        """Provides a pre-signed Amazon S3 URL in response for uploading your content. You may only use this API to
        upload attachments to a Connect Customer Case, Connect Customer Email, or Connect Customer Task.

        Args:
            instance_id: The unique identifier of the Connect Customer instance.
            associated_resource_arn: The resource to which the attached file is (being) uploaded to. The supported
                resources are Cases, Email, and Task. This value must be a valid ARN.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/attached-files/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str]("associatedResourceArn", associated_resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AttachedFilesRequestStartAttachedFileUpload | AttachedFilesRequestStartAttachedFileUploadDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartAttachedFileUploadResponse],
            error_mapper=start_attached_file_upload_error_mapper,
            request_options=request_options,
        )
