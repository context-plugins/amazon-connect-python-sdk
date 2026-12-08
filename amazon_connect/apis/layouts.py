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
from ..errors.create_domain_layout_error import CreateDomainLayoutErrorBody, create_domain_layout_error_mapper
from ..errors.create_layout_error import CreateLayoutErrorBody, create_layout_error_mapper
from ..errors.delete_domain_layout_error import DeleteDomainLayoutErrorBody, delete_domain_layout_error_mapper
from ..errors.delete_layout_error import DeleteLayoutErrorBody, delete_layout_error_mapper
from ..errors.get_domain_layout_error import GetDomainLayoutErrorBody, get_domain_layout_error_mapper
from ..errors.get_layout_error import GetLayoutErrorBody, get_layout_error_mapper
from ..errors.list_domain_layouts_error import ListDomainLayoutsErrorBody, list_domain_layouts_error_mapper
from ..errors.update_domain_layout_error import UpdateDomainLayoutErrorBody, update_domain_layout_error_mapper
from ..errors.update_layout_error import UpdateLayoutErrorBody, update_layout_error_mapper
from ..models.create_domain_layout_response import CreateDomainLayoutResponse
from ..models.create_layout_response import CreateLayoutResponse
from ..models.delete_domain_layout_response import DeleteDomainLayoutResponse
from ..models.domains_layouts_request import DomainsLayoutsRequest, DomainsLayoutsRequestDict
from ..models.domains_layouts_request_create_domain_layout import (
    DomainsLayoutsRequestCreateDomainLayout,
    DomainsLayoutsRequestCreateDomainLayoutDict,
)
from ..models.domains_layouts_request_update_domain_layout import (
    DomainsLayoutsRequestUpdateDomainLayout,
    DomainsLayoutsRequestUpdateDomainLayoutDict,
)
from ..models.domains_layouts_request_update_layout import (
    DomainsLayoutsRequestUpdateLayout,
    DomainsLayoutsRequestUpdateLayoutDict,
)
from ..models.get_domain_layout_response import GetDomainLayoutResponse
from ..models.get_layout_response import GetLayoutResponse
from ..models.list_domain_layouts_response import ListDomainLayoutsResponse
from ..models.update_domain_layout_response import UpdateDomainLayoutResponse
from ..server.server import Server


class Layouts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LayoutsWithRawResponse(client, server, auth)

    def create_domain_layout(
        self,
        domain_name: str,
        layout_definition_name: str,
        *,
        body: DomainsLayoutsRequestCreateDomainLayout | DomainsLayoutsRequestCreateDomainLayoutDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDomainLayoutResponse:
        """Creates the layout to view data for a specific domain. This API can only be invoked from the Amazon Connect
        admin website.

        Args:
            domain_name: The unique name of the domain.
            layout_definition_name: The unique name of the layout.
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
            self._with_raw_response.create_domain_layout(
                domain_name, layout_definition_name, body=body, request_options=request_options
            ),
        )

    def create_layout(
        self,
        domain_id: str,
        *,
        body: DomainsLayoutsRequest | DomainsLayoutsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateLayoutResponse:
        """Creates a layout in the Cases domain. Layouts define the following configuration in the top section and More
        Info tab of the Cases user interface: Fields to display to the users Field ordering Title and Status fields
        cannot be part of layouts since they are not configurable.

        Args:
            domain_id: The unique identifier of the Cases domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | CasesServiceQuotaExceededException | CasesAccessDeniedException | CasesResourceNotFoundException |
                CasesConflictException | CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_layout(domain_id, body=body, request_options=request_options))

    def delete_domain_layout(
        self, domain_name: str, layout_definition_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteDomainLayoutResponse:
        """Deletes the layout used to view data for a specific domain. This API can only be invoked from the Amazon
        Connect admin website.

        Args:
            domain_name: The unique name of the domain.
            layout_definition_name: The unique name of the layout.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_domain_layout(
                domain_name, layout_definition_name, request_options=request_options
            ),
        )

    def delete_layout(
        self, domain_id: str, layout_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a layout from a Cases template. You can delete up to 100 layouts per domain. After a layout is
        deleted: You can still retrieve the layout by calling GetLayout. You cannot update a deleted layout by calling
        UpdateLayout; it throws a ValidationException. Deleted layouts are not included in the ListLayouts response.

        Args:
            domain_id: The unique identifier of the Cases domain.
            layout_id: The unique identifier of the layout.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | CasesAccessDeniedException
                | CasesResourceNotFoundException | CasesConflictException | CasesThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_layout(domain_id, layout_id, request_options=request_options))

    def get_domain_layout(
        self, domain_name: str, layout_definition_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDomainLayoutResponse:
        """Gets the layout to view data for a specific domain. This API can only be invoked from the Amazon Connect
        admin website.

        Args:
            domain_name: The unique name of the domain.
            layout_definition_name: The unique name of the layout.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_domain_layout(
                domain_name, layout_definition_name, request_options=request_options
            ),
        )

    def get_layout(
        self, domain_id: str, layout_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetLayoutResponse:
        """Returns the details for the requested layout.

        Args:
            domain_id: The unique identifier of the Cases domain.
            layout_id: The unique identifier of the layout.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | CasesAccessDeniedException |
                CasesResourceNotFoundException | CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_layout(domain_id, layout_id, request_options=request_options))

    def list_domain_layouts(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDomainLayoutsResponse:
        """Lists the existing layouts that can be used to view data for a specific domain. This API can only be invoked
        from the Amazon Connect admin website.

        Args:
            domain_name: The unique name of the domain.
            next_token: Identifies the next page of results to return.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_domain_layouts(
                domain_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_domain_layout(
        self,
        domain_name: str,
        layout_definition_name: str,
        *,
        body: DomainsLayoutsRequestUpdateDomainLayout | DomainsLayoutsRequestUpdateDomainLayoutDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDomainLayoutResponse:
        """Updates the layout used to view data for a specific domain. This API can only be invoked from the Amazon
        Connect admin website.

        Args:
            domain_name: The unique name of the domain.
            layout_definition_name: The unique name of the layout.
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
            self._with_raw_response.update_domain_layout(
                domain_name, layout_definition_name, body=body, request_options=request_options
            ),
        )

    def update_layout(
        self,
        domain_id: str,
        layout_id: str,
        *,
        body: DomainsLayoutsRequestUpdateLayout | DomainsLayoutsRequestUpdateLayoutDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the attributes of an existing layout. If the action is successful, the service sends back an HTTP 200
        response with an empty HTTP body. A ValidationException is returned when you add non-existent fieldIds to a
        layout. Title and Status fields cannot be part of layouts because they are not configurable.

        Args:
            domain_id: The unique identifier of the Cases domain.
            layout_id: The unique identifier of the layout.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | CasesServiceQuotaExceededException | CasesAccessDeniedException | CasesResourceNotFoundException |
                CasesConflictException | CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_layout(domain_id, layout_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> LayoutsWithRawResponse:
        return self._with_raw_response


class AsyncLayouts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLayoutsWithRawResponse(client, server, auth)

    async def create_domain_layout(
        self,
        domain_name: str,
        layout_definition_name: str,
        *,
        body: DomainsLayoutsRequestCreateDomainLayout | DomainsLayoutsRequestCreateDomainLayoutDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDomainLayoutResponse:
        """Creates the layout to view data for a specific domain. This API can only be invoked from the Amazon Connect
        admin website.

        Args:
            domain_name: The unique name of the domain.
            layout_definition_name: The unique name of the layout.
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
            await self._with_raw_response.create_domain_layout(
                domain_name, layout_definition_name, body=body, request_options=request_options
            ),
        )

    async def create_layout(
        self,
        domain_id: str,
        *,
        body: DomainsLayoutsRequest | DomainsLayoutsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateLayoutResponse:
        """Creates a layout in the Cases domain. Layouts define the following configuration in the top section and More
        Info tab of the Cases user interface: Fields to display to the users Field ordering Title and Status fields
        cannot be part of layouts since they are not configurable.

        Args:
            domain_id: The unique identifier of the Cases domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | CasesServiceQuotaExceededException | CasesAccessDeniedException | CasesResourceNotFoundException |
                CasesConflictException | CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_layout(domain_id, body=body, request_options=request_options)
        )

    async def delete_domain_layout(
        self, domain_name: str, layout_definition_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteDomainLayoutResponse:
        """Deletes the layout used to view data for a specific domain. This API can only be invoked from the Amazon
        Connect admin website.

        Args:
            domain_name: The unique name of the domain.
            layout_definition_name: The unique name of the layout.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_domain_layout(
                domain_name, layout_definition_name, request_options=request_options
            ),
        )

    async def delete_layout(
        self, domain_id: str, layout_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a layout from a Cases template. You can delete up to 100 layouts per domain. After a layout is
        deleted: You can still retrieve the layout by calling GetLayout. You cannot update a deleted layout by calling
        UpdateLayout; it throws a ValidationException. Deleted layouts are not included in the ListLayouts response.

        Args:
            domain_id: The unique identifier of the Cases domain.
            layout_id: The unique identifier of the layout.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | CasesAccessDeniedException
                | CasesResourceNotFoundException | CasesConflictException | CasesThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_layout(domain_id, layout_id, request_options=request_options)
        )

    async def get_domain_layout(
        self, domain_name: str, layout_definition_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDomainLayoutResponse:
        """Gets the layout to view data for a specific domain. This API can only be invoked from the Amazon Connect
        admin website.

        Args:
            domain_name: The unique name of the domain.
            layout_definition_name: The unique name of the layout.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_domain_layout(
                domain_name, layout_definition_name, request_options=request_options
            ),
        )

    async def get_layout(
        self, domain_id: str, layout_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetLayoutResponse:
        """Returns the details for the requested layout.

        Args:
            domain_id: The unique identifier of the Cases domain.
            layout_id: The unique identifier of the layout.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | CasesAccessDeniedException |
                CasesResourceNotFoundException | CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_layout(domain_id, layout_id, request_options=request_options))

    async def list_domain_layouts(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDomainLayoutsResponse:
        """Lists the existing layouts that can be used to view data for a specific domain. This API can only be invoked
        from the Amazon Connect admin website.

        Args:
            domain_name: The unique name of the domain.
            next_token: Identifies the next page of results to return.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_domain_layouts(
                domain_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_domain_layout(
        self,
        domain_name: str,
        layout_definition_name: str,
        *,
        body: DomainsLayoutsRequestUpdateDomainLayout | DomainsLayoutsRequestUpdateDomainLayoutDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDomainLayoutResponse:
        """Updates the layout used to view data for a specific domain. This API can only be invoked from the Amazon
        Connect admin website.

        Args:
            domain_name: The unique name of the domain.
            layout_definition_name: The unique name of the layout.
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
            await self._with_raw_response.update_domain_layout(
                domain_name, layout_definition_name, body=body, request_options=request_options
            ),
        )

    async def update_layout(
        self,
        domain_id: str,
        layout_id: str,
        *,
        body: DomainsLayoutsRequestUpdateLayout | DomainsLayoutsRequestUpdateLayoutDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the attributes of an existing layout. If the action is successful, the service sends back an HTTP 200
        response with an empty HTTP body. A ValidationException is returned when you add non-existent fieldIds to a
        layout. Title and Status fields cannot be part of layouts because they are not configurable.

        Args:
            domain_id: The unique identifier of the Cases domain.
            layout_id: The unique identifier of the layout.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | CasesServiceQuotaExceededException | CasesAccessDeniedException | CasesResourceNotFoundException |
                CasesConflictException | CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_layout(
                domain_id, layout_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncLayoutsWithRawResponse:
        return self._with_raw_response


class LayoutsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_domain_layout(
        self,
        domain_name: str,
        layout_definition_name: str,
        *,
        body: DomainsLayoutsRequestCreateDomainLayout | DomainsLayoutsRequestCreateDomainLayoutDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDomainLayoutResponse, CreateDomainLayoutErrorBody]:
        """Creates the layout to view data for a specific domain. This API can only be invoked from the Amazon Connect
        admin website.

        Args:
            domain_name: The unique name of the domain.
            layout_definition_name: The unique name of the layout.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/layouts/{LayoutDefinitionName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("LayoutDefinitionName", layout_definition_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DomainsLayoutsRequestCreateDomainLayout | DomainsLayoutsRequestCreateDomainLayoutDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDomainLayoutResponse],
            error_mapper=create_domain_layout_error_mapper,
            request_options=request_options,
        )

    def create_layout(
        self,
        domain_id: str,
        *,
        body: DomainsLayoutsRequest | DomainsLayoutsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateLayoutResponse, CreateLayoutErrorBody]:
        """Creates a layout in the Cases domain. Layouts define the following configuration in the top section and More
        Info tab of the Cases user interface: Fields to display to the users Field ordering Title and Status fields
        cannot be part of layouts since they are not configurable.

        Args:
            domain_id: The unique identifier of the Cases domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_case_rules_api("/domains/{domainId}/layouts"),
            path_params=[param[str]("domainId", domain_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsLayoutsRequest | DomainsLayoutsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateLayoutResponse],
            error_mapper=create_layout_error_mapper,
            request_options=request_options,
        )

    def delete_domain_layout(
        self, domain_name: str, layout_definition_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDomainLayoutResponse, DeleteDomainLayoutErrorBody]:
        """Deletes the layout used to view data for a specific domain. This API can only be invoked from the Amazon
        Connect admin website.

        Args:
            domain_name: The unique name of the domain.
            layout_definition_name: The unique name of the layout.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/domains/{DomainName}/layouts/{LayoutDefinitionName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("LayoutDefinitionName", layout_definition_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteDomainLayoutResponse],
            error_mapper=delete_domain_layout_error_mapper,
            request_options=request_options,
        )

    def delete_layout(
        self, domain_id: str, layout_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteLayoutErrorBody]:
        """Deletes a layout from a Cases template. You can delete up to 100 layouts per domain. After a layout is
        deleted: You can still retrieve the layout by calling GetLayout. You cannot update a deleted layout by calling
        UpdateLayout; it throws a ValidationException. Deleted layouts are not included in the ListLayouts response.

        Args:
            domain_id: The unique identifier of the Cases domain.
            layout_id: The unique identifier of the layout.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/layouts/{layoutId}"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("layoutId", layout_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_layout_error_mapper,
            request_options=request_options,
        )

    def get_domain_layout(
        self, domain_name: str, layout_definition_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDomainLayoutResponse, GetDomainLayoutErrorBody]:
        """Gets the layout to view data for a specific domain. This API can only be invoked from the Amazon Connect
        admin website.

        Args:
            domain_name: The unique name of the domain.
            layout_definition_name: The unique name of the layout.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/layouts/{LayoutDefinitionName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("LayoutDefinitionName", layout_definition_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDomainLayoutResponse],
            error_mapper=get_domain_layout_error_mapper,
            request_options=request_options,
        )

    def get_layout(
        self, domain_id: str, layout_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetLayoutResponse, GetLayoutErrorBody]:
        """Returns the details for the requested layout.

        Args:
            domain_id: The unique identifier of the Cases domain.
            layout_id: The unique identifier of the layout.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/layouts/{layoutId}"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("layoutId", layout_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetLayoutResponse],
            error_mapper=get_layout_error_mapper,
            request_options=request_options,
        )

    def list_domain_layouts(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDomainLayoutsResponse, ListDomainLayoutsErrorBody]:
        """Lists the existing layouts that can be used to view data for a specific domain. This API can only be invoked
        from the Amazon Connect admin website.

        Args:
            domain_name: The unique name of the domain.
            next_token: Identifies the next page of results to return.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/layouts"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDomainLayoutsResponse],
            error_mapper=list_domain_layouts_error_mapper,
            request_options=request_options,
        )

    def update_domain_layout(
        self,
        domain_name: str,
        layout_definition_name: str,
        *,
        body: DomainsLayoutsRequestUpdateDomainLayout | DomainsLayoutsRequestUpdateDomainLayoutDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDomainLayoutResponse, UpdateDomainLayoutErrorBody]:
        """Updates the layout used to view data for a specific domain. This API can only be invoked from the Amazon
        Connect admin website.

        Args:
            domain_name: The unique name of the domain.
            layout_definition_name: The unique name of the layout.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}/layouts/{LayoutDefinitionName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("LayoutDefinitionName", layout_definition_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DomainsLayoutsRequestUpdateDomainLayout | DomainsLayoutsRequestUpdateDomainLayoutDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDomainLayoutResponse],
            error_mapper=update_domain_layout_error_mapper,
            request_options=request_options,
        )

    def update_layout(
        self,
        domain_id: str,
        layout_id: str,
        *,
        body: DomainsLayoutsRequestUpdateLayout | DomainsLayoutsRequestUpdateLayoutDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateLayoutErrorBody]:
        """Updates the attributes of an existing layout. If the action is successful, the service sends back an HTTP 200
        response with an empty HTTP body. A ValidationException is returned when you add non-existent fieldIds to a
        layout. Title and Status fields cannot be part of layouts because they are not configurable.

        Args:
            domain_id: The unique identifier of the Cases domain.
            layout_id: The unique identifier of the layout.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/layouts/{layoutId}"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("layoutId", layout_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsLayoutsRequestUpdateLayout | DomainsLayoutsRequestUpdateLayoutDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_layout_error_mapper,
            request_options=request_options,
        )


class AsyncLayoutsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_domain_layout(
        self,
        domain_name: str,
        layout_definition_name: str,
        *,
        body: DomainsLayoutsRequestCreateDomainLayout | DomainsLayoutsRequestCreateDomainLayoutDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDomainLayoutResponse, CreateDomainLayoutErrorBody]:
        """Creates the layout to view data for a specific domain. This API can only be invoked from the Amazon Connect
        admin website.

        Args:
            domain_name: The unique name of the domain.
            layout_definition_name: The unique name of the layout.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/layouts/{LayoutDefinitionName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("LayoutDefinitionName", layout_definition_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DomainsLayoutsRequestCreateDomainLayout | DomainsLayoutsRequestCreateDomainLayoutDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDomainLayoutResponse],
            error_mapper=create_domain_layout_error_mapper,
            request_options=request_options,
        )

    async def create_layout(
        self,
        domain_id: str,
        *,
        body: DomainsLayoutsRequest | DomainsLayoutsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateLayoutResponse, CreateLayoutErrorBody]:
        """Creates a layout in the Cases domain. Layouts define the following configuration in the top section and More
        Info tab of the Cases user interface: Fields to display to the users Field ordering Title and Status fields
        cannot be part of layouts since they are not configurable.

        Args:
            domain_id: The unique identifier of the Cases domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_case_rules_api("/domains/{domainId}/layouts"),
            path_params=[param[str]("domainId", domain_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsLayoutsRequest | DomainsLayoutsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateLayoutResponse],
            error_mapper=create_layout_error_mapper,
            request_options=request_options,
        )

    async def delete_domain_layout(
        self, domain_name: str, layout_definition_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDomainLayoutResponse, DeleteDomainLayoutErrorBody]:
        """Deletes the layout used to view data for a specific domain. This API can only be invoked from the Amazon
        Connect admin website.

        Args:
            domain_name: The unique name of the domain.
            layout_definition_name: The unique name of the layout.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/domains/{DomainName}/layouts/{LayoutDefinitionName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("LayoutDefinitionName", layout_definition_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteDomainLayoutResponse],
            error_mapper=delete_domain_layout_error_mapper,
            request_options=request_options,
        )

    async def delete_layout(
        self, domain_id: str, layout_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteLayoutErrorBody]:
        """Deletes a layout from a Cases template. You can delete up to 100 layouts per domain. After a layout is
        deleted: You can still retrieve the layout by calling GetLayout. You cannot update a deleted layout by calling
        UpdateLayout; it throws a ValidationException. Deleted layouts are not included in the ListLayouts response.

        Args:
            domain_id: The unique identifier of the Cases domain.
            layout_id: The unique identifier of the layout.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/layouts/{layoutId}"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("layoutId", layout_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_layout_error_mapper,
            request_options=request_options,
        )

    async def get_domain_layout(
        self, domain_name: str, layout_definition_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDomainLayoutResponse, GetDomainLayoutErrorBody]:
        """Gets the layout to view data for a specific domain. This API can only be invoked from the Amazon Connect
        admin website.

        Args:
            domain_name: The unique name of the domain.
            layout_definition_name: The unique name of the layout.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/layouts/{LayoutDefinitionName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("LayoutDefinitionName", layout_definition_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDomainLayoutResponse],
            error_mapper=get_domain_layout_error_mapper,
            request_options=request_options,
        )

    async def get_layout(
        self, domain_id: str, layout_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetLayoutResponse, GetLayoutErrorBody]:
        """Returns the details for the requested layout.

        Args:
            domain_id: The unique identifier of the Cases domain.
            layout_id: The unique identifier of the layout.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/layouts/{layoutId}"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("layoutId", layout_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetLayoutResponse],
            error_mapper=get_layout_error_mapper,
            request_options=request_options,
        )

    async def list_domain_layouts(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDomainLayoutsResponse, ListDomainLayoutsErrorBody]:
        """Lists the existing layouts that can be used to view data for a specific domain. This API can only be invoked
        from the Amazon Connect admin website.

        Args:
            domain_name: The unique name of the domain.
            next_token: Identifies the next page of results to return.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/layouts"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDomainLayoutsResponse],
            error_mapper=list_domain_layouts_error_mapper,
            request_options=request_options,
        )

    async def update_domain_layout(
        self,
        domain_name: str,
        layout_definition_name: str,
        *,
        body: DomainsLayoutsRequestUpdateDomainLayout | DomainsLayoutsRequestUpdateDomainLayoutDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDomainLayoutResponse, UpdateDomainLayoutErrorBody]:
        """Updates the layout used to view data for a specific domain. This API can only be invoked from the Amazon
        Connect admin website.

        Args:
            domain_name: The unique name of the domain.
            layout_definition_name: The unique name of the layout.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}/layouts/{LayoutDefinitionName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("LayoutDefinitionName", layout_definition_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DomainsLayoutsRequestUpdateDomainLayout | DomainsLayoutsRequestUpdateDomainLayoutDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDomainLayoutResponse],
            error_mapper=update_domain_layout_error_mapper,
            request_options=request_options,
        )

    async def update_layout(
        self,
        domain_id: str,
        layout_id: str,
        *,
        body: DomainsLayoutsRequestUpdateLayout | DomainsLayoutsRequestUpdateLayoutDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateLayoutErrorBody]:
        """Updates the attributes of an existing layout. If the action is successful, the service sends back an HTTP 200
        response with an empty HTTP body. A ValidationException is returned when you add non-existent fieldIds to a
        layout. Title and Status fields cannot be part of layouts because they are not configurable.

        Args:
            domain_id: The unique identifier of the Cases domain.
            layout_id: The unique identifier of the layout.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/layouts/{layoutId}"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("layoutId", layout_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsLayoutsRequestUpdateLayout | DomainsLayoutsRequestUpdateLayoutDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_layout_error_mapper,
            request_options=request_options,
        )
