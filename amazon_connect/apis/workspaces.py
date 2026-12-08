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
from ..errors.create_workspace_error import CreateWorkspaceErrorBody, create_workspace_error_mapper
from ..errors.delete_workspace_error import DeleteWorkspaceErrorBody, delete_workspace_error_mapper
from ..errors.describe_workspace_error import DescribeWorkspaceErrorBody, describe_workspace_error_mapper
from ..errors.list_workspaces_error import ListWorkspacesErrorBody, list_workspaces_error_mapper
from ..models.create_workspace_response import CreateWorkspaceResponse
from ..models.describe_workspace_response import DescribeWorkspaceResponse
from ..models.list_workspaces_response import ListWorkspacesResponse
from ..models.workspaces_request import WorkspacesRequest, WorkspacesRequestDict
from ..server.server import Server


class Workspaces:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WorkspacesWithRawResponse(client, server, auth)

    def create_workspace(
        self,
        instance_id: str,
        *,
        body: WorkspacesRequest | WorkspacesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateWorkspaceResponse:
        """Creates a workspace that defines the user experience by mapping views to pages. Workspaces can be assigned to
        users or routing profiles.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException LimitExceededException; ThrottlingException
                ResourceNotFoundException ServiceQuotaExceededException ``error`` is ``InvalidParameterException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                DuplicateResourceException | LimitExceededException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.create_workspace(instance_id, body=body, request_options=request_options))

    def delete_workspace(
        self, instance_id: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a workspace and removes all associated view and resource assignments.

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
            self._with_raw_response.delete_workspace(instance_id, workspace_id, request_options=request_options)
        )

    def describe_workspace(
        self, instance_id: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeWorkspaceResponse:
        """Retrieves details about a workspace, including its configuration and metadata.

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
            self._with_raw_response.describe_workspace(instance_id, workspace_id, request_options=request_options)
        )

    def list_workspaces(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListWorkspacesResponse:
        """Lists the workspaces in an Amazon Connect instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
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
            self._with_raw_response.list_workspaces(
                instance_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> WorkspacesWithRawResponse:
        return self._with_raw_response


class AsyncWorkspaces:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWorkspacesWithRawResponse(client, server, auth)

    async def create_workspace(
        self,
        instance_id: str,
        *,
        body: WorkspacesRequest | WorkspacesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateWorkspaceResponse:
        """Creates a workspace that defines the user experience by mapping views to pages. Workspaces can be assigned to
        users or routing profiles.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException LimitExceededException; ThrottlingException
                ResourceNotFoundException ServiceQuotaExceededException ``error`` is ``InvalidParameterException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException |
                DuplicateResourceException | LimitExceededException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_workspace(instance_id, body=body, request_options=request_options)
        )

    async def delete_workspace(
        self, instance_id: str, workspace_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a workspace and removes all associated view and resource assignments.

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
            await self._with_raw_response.delete_workspace(instance_id, workspace_id, request_options=request_options)
        )

    async def describe_workspace(
        self, instance_id: str, workspace_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeWorkspaceResponse:
        """Retrieves details about a workspace, including its configuration and metadata.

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
            await self._with_raw_response.describe_workspace(instance_id, workspace_id, request_options=request_options)
        )

    async def list_workspaces(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListWorkspacesResponse:
        """Lists the workspaces in an Amazon Connect instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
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
            await self._with_raw_response.list_workspaces(
                instance_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncWorkspacesWithRawResponse:
        return self._with_raw_response


class WorkspacesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_workspace(
        self,
        instance_id: str,
        *,
        body: WorkspacesRequest | WorkspacesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWorkspaceResponse, CreateWorkspaceErrorBody]:
        """Creates a workspace that defines the user experience by mapping views to pages. Workspaces can be assigned to
        users or routing profiles.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/workspaces/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesRequest | WorkspacesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateWorkspaceResponse],
            error_mapper=create_workspace_error_mapper,
            request_options=request_options,
        )

    def delete_workspace(
        self, instance_id: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteWorkspaceErrorBody]:
        """Deletes a workspace and removes all associated view and resource assignments.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/workspaces/{InstanceId}/{WorkspaceId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("WorkspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_workspace_error_mapper,
            request_options=request_options,
        )

    def describe_workspace(
        self, instance_id: str, workspace_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeWorkspaceResponse, DescribeWorkspaceErrorBody]:
        """Retrieves details about a workspace, including its configuration and metadata.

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
            url_template=self._server.default("/workspaces/{InstanceId}/{WorkspaceId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("WorkspaceId", workspace_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeWorkspaceResponse],
            error_mapper=describe_workspace_error_mapper,
            request_options=request_options,
        )

    def list_workspaces(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkspacesResponse, ListWorkspacesErrorBody]:
        """Lists the workspaces in an Amazon Connect instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWorkspacesResponse],
            error_mapper=list_workspaces_error_mapper,
            request_options=request_options,
        )


class AsyncWorkspacesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_workspace(
        self,
        instance_id: str,
        *,
        body: WorkspacesRequest | WorkspacesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateWorkspaceResponse, CreateWorkspaceErrorBody]:
        """Creates a workspace that defines the user experience by mapping views to pages. Workspaces can be assigned to
        users or routing profiles.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/workspaces/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesRequest | WorkspacesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateWorkspaceResponse],
            error_mapper=create_workspace_error_mapper,
            request_options=request_options,
        )

    async def delete_workspace(
        self, instance_id: str, workspace_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteWorkspaceErrorBody]:
        """Deletes a workspace and removes all associated view and resource assignments.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/workspaces/{InstanceId}/{WorkspaceId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("WorkspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_workspace_error_mapper,
            request_options=request_options,
        )

    async def describe_workspace(
        self, instance_id: str, workspace_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeWorkspaceResponse, DescribeWorkspaceErrorBody]:
        """Retrieves details about a workspace, including its configuration and metadata.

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
            url_template=self._server.default("/workspaces/{InstanceId}/{WorkspaceId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("WorkspaceId", workspace_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeWorkspaceResponse],
            error_mapper=describe_workspace_error_mapper,
            request_options=request_options,
        )

    async def list_workspaces(
        self,
        instance_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkspacesResponse, ListWorkspacesErrorBody]:
        """Lists the workspaces in an Amazon Connect instance.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWorkspacesResponse],
            error_mapper=list_workspaces_error_mapper,
            request_options=request_options,
        )
