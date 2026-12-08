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
from ..errors.create_integration_workflow_error import (
    CreateIntegrationWorkflowErrorBody,
    create_integration_workflow_error_mapper,
)
from ..errors.delete_workflow_error import DeleteWorkflowErrorBody, delete_workflow_error_mapper
from ..errors.get_workflow_error import GetWorkflowErrorBody, get_workflow_error_mapper
from ..errors.list_workflows_error import ListWorkflowsErrorBody, list_workflows_error_mapper
from ..models.create_integration_workflow_response import CreateIntegrationWorkflowResponse
from ..models.domains_workflows_integrations_request import (
    DomainsWorkflowsIntegrationsRequest,
    DomainsWorkflowsIntegrationsRequestDict,
)
from ..models.domains_workflows_request import DomainsWorkflowsRequest, DomainsWorkflowsRequestDict
from ..models.get_workflow_response import GetWorkflowResponse
from ..models.list_workflows_response import ListWorkflowsResponse
from ..server.server import Server


class Workflows:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WorkflowsWithRawResponse(client, server, auth)

    def create_integration_workflow(
        self,
        domain_name: str,
        *,
        body: DomainsWorkflowsIntegrationsRequest | DomainsWorkflowsIntegrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateIntegrationWorkflowResponse:
        """Creates an integration workflow. An integration workflow is an async process which ingests historic data and
        sets up an integration for ongoing updates. The supported Amazon AppFlow sources are Salesforce, ServiceNow, and
        Marketo.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.create_integration_workflow(domain_name, body=body, request_options=request_options)
        )

    def delete_workflow(
        self, domain_name: str, workflow_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the specified workflow and all its corresponding resources. This is an async process.

        Args:
            domain_name: The unique name of the domain.
            workflow_id: Unique identifier for the workflow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_workflow(domain_name, workflow_id, request_options=request_options)
        )

    def get_workflow(
        self, domain_name: str, workflow_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetWorkflowResponse:
        """Get details of specified workflow.

        Args:
            domain_name: The unique name of the domain.
            workflow_id: Unique identifier for the workflow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_workflow(domain_name, workflow_id, request_options=request_options))

    def list_workflows(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DomainsWorkflowsRequest | DomainsWorkflowsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListWorkflowsResponse:
        """Query to list all workflows.

        Args:
            domain_name: The unique name of the domain.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_workflows(
                domain_name, next_token=next_token, max_results=max_results, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> WorkflowsWithRawResponse:
        return self._with_raw_response


class AsyncWorkflows:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWorkflowsWithRawResponse(client, server, auth)

    async def create_integration_workflow(
        self,
        domain_name: str,
        *,
        body: DomainsWorkflowsIntegrationsRequest | DomainsWorkflowsIntegrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateIntegrationWorkflowResponse:
        """Creates an integration workflow. An integration workflow is an async process which ingests historic data and
        sets up an integration for ongoing updates. The supported Amazon AppFlow sources are Salesforce, ServiceNow, and
        Marketo.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_integration_workflow(
                domain_name, body=body, request_options=request_options
            ),
        )

    async def delete_workflow(
        self, domain_name: str, workflow_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the specified workflow and all its corresponding resources. This is an async process.

        Args:
            domain_name: The unique name of the domain.
            workflow_id: Unique identifier for the workflow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_workflow(domain_name, workflow_id, request_options=request_options)
        )

    async def get_workflow(
        self, domain_name: str, workflow_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetWorkflowResponse:
        """Get details of specified workflow.

        Args:
            domain_name: The unique name of the domain.
            workflow_id: Unique identifier for the workflow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_workflow(domain_name, workflow_id, request_options=request_options)
        )

    async def list_workflows(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DomainsWorkflowsRequest | DomainsWorkflowsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListWorkflowsResponse:
        """Query to list all workflows.

        Args:
            domain_name: The unique name of the domain.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_workflows(
                domain_name, next_token=next_token, max_results=max_results, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncWorkflowsWithRawResponse:
        return self._with_raw_response


class WorkflowsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_integration_workflow(
        self,
        domain_name: str,
        *,
        body: DomainsWorkflowsIntegrationsRequest | DomainsWorkflowsIntegrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIntegrationWorkflowResponse, CreateIntegrationWorkflowErrorBody]:
        """Creates an integration workflow. An integration workflow is an async process which ingests historic data and
        sets up an integration for ongoing updates. The supported Amazon AppFlow sources are Salesforce, ServiceNow, and
        Marketo.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/workflows/integrations"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsWorkflowsIntegrationsRequest | DomainsWorkflowsIntegrationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateIntegrationWorkflowResponse],
            error_mapper=create_integration_workflow_error_mapper,
            request_options=request_options,
        )

    def delete_workflow(
        self, domain_name: str, workflow_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteWorkflowErrorBody]:
        """Deletes the specified workflow and all its corresponding resources. This is an async process.

        Args:
            domain_name: The unique name of the domain.
            workflow_id: Unique identifier for the workflow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/domains/{DomainName}/workflows/{WorkflowId}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("WorkflowId", workflow_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_workflow_error_mapper,
            request_options=request_options,
        )

    def get_workflow(
        self, domain_name: str, workflow_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetWorkflowResponse, GetWorkflowErrorBody]:
        """Get details of specified workflow.

        Args:
            domain_name: The unique name of the domain.
            workflow_id: Unique identifier for the workflow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/workflows/{WorkflowId}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("WorkflowId", workflow_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetWorkflowResponse],
            error_mapper=get_workflow_error_mapper,
            request_options=request_options,
        )

    def list_workflows(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DomainsWorkflowsRequest | DomainsWorkflowsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkflowsResponse, ListWorkflowsErrorBody]:
        """Query to list all workflows.

        Args:
            domain_name: The unique name of the domain.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/workflows"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsWorkflowsRequest | DomainsWorkflowsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListWorkflowsResponse],
            error_mapper=list_workflows_error_mapper,
            request_options=request_options,
        )


class AsyncWorkflowsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_integration_workflow(
        self,
        domain_name: str,
        *,
        body: DomainsWorkflowsIntegrationsRequest | DomainsWorkflowsIntegrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIntegrationWorkflowResponse, CreateIntegrationWorkflowErrorBody]:
        """Creates an integration workflow. An integration workflow is an async process which ingests historic data and
        sets up an integration for ongoing updates. The supported Amazon AppFlow sources are Salesforce, ServiceNow, and
        Marketo.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/workflows/integrations"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsWorkflowsIntegrationsRequest | DomainsWorkflowsIntegrationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateIntegrationWorkflowResponse],
            error_mapper=create_integration_workflow_error_mapper,
            request_options=request_options,
        )

    async def delete_workflow(
        self, domain_name: str, workflow_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteWorkflowErrorBody]:
        """Deletes the specified workflow and all its corresponding resources. This is an async process.

        Args:
            domain_name: The unique name of the domain.
            workflow_id: Unique identifier for the workflow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/domains/{DomainName}/workflows/{WorkflowId}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("WorkflowId", workflow_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_workflow_error_mapper,
            request_options=request_options,
        )

    async def get_workflow(
        self, domain_name: str, workflow_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetWorkflowResponse, GetWorkflowErrorBody]:
        """Get details of specified workflow.

        Args:
            domain_name: The unique name of the domain.
            workflow_id: Unique identifier for the workflow.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/workflows/{WorkflowId}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("WorkflowId", workflow_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetWorkflowResponse],
            error_mapper=get_workflow_error_mapper,
            request_options=request_options,
        )

    async def list_workflows(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        body: DomainsWorkflowsRequest | DomainsWorkflowsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListWorkflowsResponse, ListWorkflowsErrorBody]:
        """Query to list all workflows.

        Args:
            domain_name: The unique name of the domain.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/workflows"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsWorkflowsRequest | DomainsWorkflowsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListWorkflowsResponse],
            error_mapper=list_workflows_error_mapper,
            request_options=request_options,
        )
