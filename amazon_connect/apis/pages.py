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
from ..errors.create_workspace_page_error import CreateWorkspacePageErrorBody, create_workspace_page_error_mapper
from ..errors.delete_workspace_page_error import DeleteWorkspacePageErrorBody, delete_workspace_page_error_mapper
from ..errors.list_workspace_pages_error import ListWorkspacePagesErrorBody, list_workspace_pages_error_mapper
from ..errors.update_workspace_page_error import UpdateWorkspacePageErrorBody, update_workspace_page_error_mapper
from ..models.list_workspace_pages_response import ListWorkspacePagesResponse
from ..models.workspaces_pages_page_request import WorkspacesPagesPageRequest, WorkspacesPagesPageRequestDict
from ..models.workspaces_pages_request import WorkspacesPagesRequest, WorkspacesPagesRequestDict
from ..server.server import Server


class Pages:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PagesWithRawResponse(client, server, auth)

    def create_workspace_page(
        self,
        instance_id: str,
        workspace_id: str,
        *,
        body: WorkspacesPagesRequest | WorkspacesPagesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates a view with a page in a workspace, defining what users see when they navigate to that page.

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
            ApiError: AccessDeniedException DuplicateResourceException; ResourceConflictException
                InternalServiceException InvalidParameterException; InvalidRequestException LimitExceededException;
                ThrottlingException ResourceNotFoundException ServiceQuotaExceededException ``error`` is
                ``InvalidParameterException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | DuplicateResourceException | LimitExceededException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.create_workspace_page(
                instance_id, workspace_id, body=body, request_options=request_options
            ),
        )

    def delete_workspace_page(
        self, instance_id: str, workspace_id: str, page: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes the association between a view and a page in a workspace. The page will display the default view
        after deletion.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            page: The page identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceConflictException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException |
                ResourceConflictException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_workspace_page(
                instance_id, workspace_id, page, request_options=request_options
            ),
        )

    def list_workspace_pages(
        self,
        instance_id: str,
        workspace_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListWorkspacePagesResponse:
        """Lists the page configurations in a workspace, including the views assigned to each page.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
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
            self._with_raw_response.list_workspace_pages(
                instance_id,
                workspace_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def update_workspace_page(
        self,
        instance_id: str,
        workspace_id: str,
        page: str,
        *,
        body: WorkspacesPagesPageRequest | WorkspacesPagesPageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the configuration of a page in a workspace, including the associated view and input data.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            page: The current page identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException; ResourceConflictException
                InternalServiceException InvalidParameterException; InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | DuplicateResourceException | ThrottlingException | InternalServiceException
                | RawError``."""
        return unwrap(
            self._with_raw_response.update_workspace_page(
                instance_id, workspace_id, page, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> PagesWithRawResponse:
        return self._with_raw_response


class AsyncPages:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPagesWithRawResponse(client, server, auth)

    async def create_workspace_page(
        self,
        instance_id: str,
        workspace_id: str,
        *,
        body: WorkspacesPagesRequest | WorkspacesPagesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Associates a view with a page in a workspace, defining what users see when they navigate to that page.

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
            ApiError: AccessDeniedException DuplicateResourceException; ResourceConflictException
                InternalServiceException InvalidParameterException; InvalidRequestException LimitExceededException;
                ThrottlingException ResourceNotFoundException ServiceQuotaExceededException ``error`` is
                ``InvalidParameterException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | DuplicateResourceException | LimitExceededException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_workspace_page(
                instance_id, workspace_id, body=body, request_options=request_options
            ),
        )

    async def delete_workspace_page(
        self,
        instance_id: str,
        workspace_id: str,
        page: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Removes the association between a view and a page in a workspace. The page will display the default view
        after deletion.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            page: The page identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceConflictException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException |
                ResourceConflictException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_workspace_page(
                instance_id, workspace_id, page, request_options=request_options
            ),
        )

    async def list_workspace_pages(
        self,
        instance_id: str,
        workspace_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListWorkspacePagesResponse:
        """Lists the page configurations in a workspace, including the views assigned to each page.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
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
            await self._with_raw_response.list_workspace_pages(
                instance_id,
                workspace_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def update_workspace_page(
        self,
        instance_id: str,
        workspace_id: str,
        page: str,
        *,
        body: WorkspacesPagesPageRequest | WorkspacesPagesPageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the configuration of a page in a workspace, including the associated view and input data.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            page: The current page identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException; ResourceConflictException
                InternalServiceException InvalidParameterException; InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | DuplicateResourceException | ThrottlingException | InternalServiceException
                | RawError``."""
        return unwrap(
            await self._with_raw_response.update_workspace_page(
                instance_id, workspace_id, page, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPagesWithRawResponse:
        return self._with_raw_response


class PagesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_workspace_page(
        self,
        instance_id: str,
        workspace_id: str,
        *,
        body: WorkspacesPagesRequest | WorkspacesPagesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CreateWorkspacePageErrorBody]:
        """Associates a view with a page in a workspace, defining what users see when they navigate to that page.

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
            http_method="PUT",
            url_template=self._server.default("/workspaces/{InstanceId}/{WorkspaceId}/pages"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("WorkspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesPagesRequest | WorkspacesPagesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=create_workspace_page_error_mapper,
            request_options=request_options,
        )

    def delete_workspace_page(
        self, instance_id: str, workspace_id: str, page: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteWorkspacePageErrorBody]:
        """Removes the association between a view and a page in a workspace. The page will display the default view
        after deletion.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            page: The page identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/workspaces/{InstanceId}/{WorkspaceId}/pages/{Page}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("WorkspaceId", workspace_id),
                param[str]("Page", page),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_workspace_page_error_mapper,
            request_options=request_options,
        )

    def list_workspace_pages(
        self,
        instance_id: str,
        workspace_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkspacePagesResponse, ListWorkspacePagesErrorBody]:
        """Lists the page configurations in a workspace, including the views assigned to each page.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces/{InstanceId}/{WorkspaceId}/pages"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("WorkspaceId", workspace_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWorkspacePagesResponse],
            error_mapper=list_workspace_pages_error_mapper,
            request_options=request_options,
        )

    def update_workspace_page(
        self,
        instance_id: str,
        workspace_id: str,
        page: str,
        *,
        body: WorkspacesPagesPageRequest | WorkspacesPagesPageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateWorkspacePageErrorBody]:
        """Updates the configuration of a page in a workspace, including the associated view and input data.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            page: The current page identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workspaces/{InstanceId}/{WorkspaceId}/pages/{Page}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("WorkspaceId", workspace_id),
                param[str]("Page", page),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesPagesPageRequest | WorkspacesPagesPageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_workspace_page_error_mapper,
            request_options=request_options,
        )


class AsyncPagesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_workspace_page(
        self,
        instance_id: str,
        workspace_id: str,
        *,
        body: WorkspacesPagesRequest | WorkspacesPagesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CreateWorkspacePageErrorBody]:
        """Associates a view with a page in a workspace, defining what users see when they navigate to that page.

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
            http_method="PUT",
            url_template=self._server.default("/workspaces/{InstanceId}/{WorkspaceId}/pages"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("WorkspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesPagesRequest | WorkspacesPagesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=create_workspace_page_error_mapper,
            request_options=request_options,
        )

    async def delete_workspace_page(
        self,
        instance_id: str,
        workspace_id: str,
        page: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteWorkspacePageErrorBody]:
        """Removes the association between a view and a page in a workspace. The page will display the default view
        after deletion.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            page: The page identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/workspaces/{InstanceId}/{WorkspaceId}/pages/{Page}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("WorkspaceId", workspace_id),
                param[str]("Page", page),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_workspace_page_error_mapper,
            request_options=request_options,
        )

    async def list_workspace_pages(
        self,
        instance_id: str,
        workspace_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkspacePagesResponse, ListWorkspacePagesErrorBody]:
        """Lists the page configurations in a workspace, including the views assigned to each page.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/workspaces/{InstanceId}/{WorkspaceId}/pages"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("WorkspaceId", workspace_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWorkspacePagesResponse],
            error_mapper=list_workspace_pages_error_mapper,
            request_options=request_options,
        )

    async def update_workspace_page(
        self,
        instance_id: str,
        workspace_id: str,
        page: str,
        *,
        body: WorkspacesPagesPageRequest | WorkspacesPagesPageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateWorkspacePageErrorBody]:
        """Updates the configuration of a page in a workspace, including the associated view and input data.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            page: The current page identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workspaces/{InstanceId}/{WorkspaceId}/pages/{Page}"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("WorkspaceId", workspace_id),
                param[str]("Page", page),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesPagesPageRequest | WorkspacesPagesPageRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_workspace_page_error_mapper,
            request_options=request_options,
        )
