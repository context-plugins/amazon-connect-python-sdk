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
from ..errors.delete_workspace_media_error import DeleteWorkspaceMediaErrorBody, delete_workspace_media_error_mapper
from ..errors.import_workspace_media_error import ImportWorkspaceMediaErrorBody, import_workspace_media_error_mapper
from ..errors.list_workspace_media_error import ListWorkspaceMediaErrorBody, list_workspace_media_error_mapper
from ..models.enums.media_type import MediaTypeOrStr
from ..models.list_workspace_media_response import ListWorkspaceMediaResponse
from ..models.workspaces_media_request import WorkspacesMediaRequest, WorkspacesMediaRequestDict
from ..server.server import Server


class Media:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MediaWithRawResponse(client, server, auth)

    def delete_workspace_media(
        self,
        instance_id: str,
        workspace_id: str,
        media_type: MediaTypeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a media asset (such as a logo) from a workspace.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            media_type: The type of media to delete. Valid values are: IMAGE_LOGO_FAVICON and IMAGE_LOGO_HORIZONTAL.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_workspace_media(
                instance_id, workspace_id, media_type, request_options=request_options
            ),
        )

    def import_workspace_media(
        self,
        instance_id: str,
        workspace_id: str,
        *,
        body: WorkspacesMediaRequest | WorkspacesMediaRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Imports a media asset (such as a logo) for use in a workspace.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.import_workspace_media(
                instance_id, workspace_id, body=body, request_options=request_options
            ),
        )

    def list_workspace_media(
        self, instance_id: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ListWorkspaceMediaResponse:
        """Lists media assets (such as logos) associated with a workspace.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_workspace_media(instance_id, workspace_id, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> MediaWithRawResponse:
        return self._with_raw_response


class AsyncMedia:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMediaWithRawResponse(client, server, auth)

    async def delete_workspace_media(
        self,
        instance_id: str,
        workspace_id: str,
        media_type: MediaTypeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a media asset (such as a logo) from a workspace.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            media_type: The type of media to delete. Valid values are: IMAGE_LOGO_FAVICON and IMAGE_LOGO_HORIZONTAL.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_workspace_media(
                instance_id, workspace_id, media_type, request_options=request_options
            ),
        )

    async def import_workspace_media(
        self,
        instance_id: str,
        workspace_id: str,
        *,
        body: WorkspacesMediaRequest | WorkspacesMediaRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Imports a media asset (such as a logo) for use in a workspace.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.import_workspace_media(
                instance_id, workspace_id, body=body, request_options=request_options
            ),
        )

    async def list_workspace_media(
        self, instance_id: str, workspace_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ListWorkspaceMediaResponse:
        """Lists media assets (such as logos) associated with a workspace.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_workspace_media(
                instance_id, workspace_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMediaWithRawResponse:
        return self._with_raw_response


class MediaWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_workspace_media(
        self,
        instance_id: str,
        workspace_id: str,
        media_type: MediaTypeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteWorkspaceMediaErrorBody]:
        """Deletes a media asset (such as a logo) from a workspace.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            media_type: The type of media to delete. Valid values are: IMAGE_LOGO_FAVICON and IMAGE_LOGO_HORIZONTAL.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/workspaces/{InstanceId}/{WorkspaceId}/media"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("WorkspaceId", workspace_id)],
            query_params=[param[MediaTypeOrStr]("mediaType", media_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_workspace_media_error_mapper,
            request_options=request_options,
        )

    def import_workspace_media(
        self,
        instance_id: str,
        workspace_id: str,
        *,
        body: WorkspacesMediaRequest | WorkspacesMediaRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ImportWorkspaceMediaErrorBody]:
        """Imports a media asset (such as a logo) for use in a workspace.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workspaces/{InstanceId}/{WorkspaceId}/media"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("WorkspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesMediaRequest | WorkspacesMediaRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=import_workspace_media_error_mapper,
            request_options=request_options,
        )

    def list_workspace_media(
        self, instance_id: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListWorkspaceMediaResponse, ListWorkspaceMediaErrorBody]:
        """Lists media assets (such as logos) associated with a workspace.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces/{InstanceId}/{WorkspaceId}/media"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("WorkspaceId", workspace_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWorkspaceMediaResponse],
            error_mapper=list_workspace_media_error_mapper,
            request_options=request_options,
        )


class AsyncMediaWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_workspace_media(
        self,
        instance_id: str,
        workspace_id: str,
        media_type: MediaTypeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteWorkspaceMediaErrorBody]:
        """Deletes a media asset (such as a logo) from a workspace.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            media_type: The type of media to delete. Valid values are: IMAGE_LOGO_FAVICON and IMAGE_LOGO_HORIZONTAL.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/workspaces/{InstanceId}/{WorkspaceId}/media"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("WorkspaceId", workspace_id)],
            query_params=[param[MediaTypeOrStr]("mediaType", media_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_workspace_media_error_mapper,
            request_options=request_options,
        )

    async def import_workspace_media(
        self,
        instance_id: str,
        workspace_id: str,
        *,
        body: WorkspacesMediaRequest | WorkspacesMediaRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ImportWorkspaceMediaErrorBody]:
        """Imports a media asset (such as a logo) for use in a workspace.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workspaces/{InstanceId}/{WorkspaceId}/media"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("WorkspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesMediaRequest | WorkspacesMediaRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=import_workspace_media_error_mapper,
            request_options=request_options,
        )

    async def list_workspace_media(
        self, instance_id: str, workspace_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ListWorkspaceMediaResponse, ListWorkspaceMediaErrorBody]:
        """Lists media assets (such as logos) associated with a workspace.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces/{InstanceId}/{WorkspaceId}/media"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("WorkspaceId", workspace_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWorkspaceMediaResponse],
            error_mapper=list_workspace_media_error_mapper,
            request_options=request_options,
        )
