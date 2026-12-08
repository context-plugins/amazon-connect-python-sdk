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
from ..errors.create_segment_definition_error import (
    CreateSegmentDefinitionErrorBody,
    create_segment_definition_error_mapper,
)
from ..errors.delete_segment_definition_error import (
    DeleteSegmentDefinitionErrorBody,
    delete_segment_definition_error_mapper,
)
from ..errors.get_segment_definition_error import GetSegmentDefinitionErrorBody, get_segment_definition_error_mapper
from ..errors.list_segment_definitions_error import (
    ListSegmentDefinitionsErrorBody,
    list_segment_definitions_error_mapper,
)
from ..models.create_segment_definition_response import CreateSegmentDefinitionResponse
from ..models.delete_segment_definition_response import DeleteSegmentDefinitionResponse
from ..models.domains_segment_definitions_request import (
    DomainsSegmentDefinitionsRequest,
    DomainsSegmentDefinitionsRequestDict,
)
from ..models.get_segment_definition_response import GetSegmentDefinitionResponse
from ..models.list_segment_definitions_response import ListSegmentDefinitionsResponse
from ..server.server import Server


class SegmentDefinitions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SegmentDefinitionsWithRawResponse(client, server, auth)

    def create_segment_definition(
        self,
        domain_name: str,
        segment_definition_name: str,
        *,
        body: DomainsSegmentDefinitionsRequest | DomainsSegmentDefinitionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateSegmentDefinitionResponse:
        """Creates a segment definition associated to the given domain.

        Args:
            domain_name: The unique name of the domain.
            segment_definition_name: The unique name of the segment definition.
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
            self._with_raw_response.create_segment_definition(
                domain_name, segment_definition_name, body=body, request_options=request_options
            ),
        )

    def delete_segment_definition(
        self, domain_name: str, segment_definition_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteSegmentDefinitionResponse:
        """Deletes a segment definition from the domain.

        Args:
            domain_name: The unique name of the domain.
            segment_definition_name: The unique name of the segment definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_segment_definition(
                domain_name, segment_definition_name, request_options=request_options
            ),
        )

    def get_segment_definition(
        self, domain_name: str, segment_definition_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetSegmentDefinitionResponse:
        """Gets a segment definition from the domain.

        Args:
            domain_name: The unique name of the domain.
            segment_definition_name: The unique name of the segment definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_segment_definition(
                domain_name, segment_definition_name, request_options=request_options
            ),
        )

    def list_segment_definitions(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSegmentDefinitionsResponse:
        """Lists all segment definitions under a domain.

        Args:
            domain_name: The unique identifier of the domain.
            max_results: The maximum number of objects returned per page.
            next_token: The pagination token from the previous call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_segment_definitions(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> SegmentDefinitionsWithRawResponse:
        return self._with_raw_response


class AsyncSegmentDefinitions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSegmentDefinitionsWithRawResponse(client, server, auth)

    async def create_segment_definition(
        self,
        domain_name: str,
        segment_definition_name: str,
        *,
        body: DomainsSegmentDefinitionsRequest | DomainsSegmentDefinitionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateSegmentDefinitionResponse:
        """Creates a segment definition associated to the given domain.

        Args:
            domain_name: The unique name of the domain.
            segment_definition_name: The unique name of the segment definition.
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
            await self._with_raw_response.create_segment_definition(
                domain_name, segment_definition_name, body=body, request_options=request_options
            ),
        )

    async def delete_segment_definition(
        self,
        domain_name: str,
        segment_definition_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteSegmentDefinitionResponse:
        """Deletes a segment definition from the domain.

        Args:
            domain_name: The unique name of the domain.
            segment_definition_name: The unique name of the segment definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_segment_definition(
                domain_name, segment_definition_name, request_options=request_options
            ),
        )

    async def get_segment_definition(
        self,
        domain_name: str,
        segment_definition_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetSegmentDefinitionResponse:
        """Gets a segment definition from the domain.

        Args:
            domain_name: The unique name of the domain.
            segment_definition_name: The unique name of the segment definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_segment_definition(
                domain_name, segment_definition_name, request_options=request_options
            ),
        )

    async def list_segment_definitions(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSegmentDefinitionsResponse:
        """Lists all segment definitions under a domain.

        Args:
            domain_name: The unique identifier of the domain.
            max_results: The maximum number of objects returned per page.
            next_token: The pagination token from the previous call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_segment_definitions(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSegmentDefinitionsWithRawResponse:
        return self._with_raw_response


class SegmentDefinitionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_segment_definition(
        self,
        domain_name: str,
        segment_definition_name: str,
        *,
        body: DomainsSegmentDefinitionsRequest | DomainsSegmentDefinitionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSegmentDefinitionResponse, CreateSegmentDefinitionErrorBody]:
        """Creates a segment definition associated to the given domain.

        Args:
            domain_name: The unique name of the domain.
            segment_definition_name: The unique name of the segment definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/segment-definitions/{SegmentDefinitionName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("SegmentDefinitionName", segment_definition_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsSegmentDefinitionsRequest | DomainsSegmentDefinitionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateSegmentDefinitionResponse],
            error_mapper=create_segment_definition_error_mapper,
            request_options=request_options,
        )

    def delete_segment_definition(
        self, domain_name: str, segment_definition_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteSegmentDefinitionResponse, DeleteSegmentDefinitionErrorBody]:
        """Deletes a segment definition from the domain.

        Args:
            domain_name: The unique name of the domain.
            segment_definition_name: The unique name of the segment definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/domains/{DomainName}/segment-definitions/{SegmentDefinitionName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("SegmentDefinitionName", segment_definition_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteSegmentDefinitionResponse],
            error_mapper=delete_segment_definition_error_mapper,
            request_options=request_options,
        )

    def get_segment_definition(
        self, domain_name: str, segment_definition_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSegmentDefinitionResponse, GetSegmentDefinitionErrorBody]:
        """Gets a segment definition from the domain.

        Args:
            domain_name: The unique name of the domain.
            segment_definition_name: The unique name of the segment definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/segment-definitions/{SegmentDefinitionName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("SegmentDefinitionName", segment_definition_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSegmentDefinitionResponse],
            error_mapper=get_segment_definition_error_mapper,
            request_options=request_options,
        )

    def list_segment_definitions(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSegmentDefinitionsResponse, ListSegmentDefinitionsErrorBody]:
        """Lists all segment definitions under a domain.

        Args:
            domain_name: The unique identifier of the domain.
            max_results: The maximum number of objects returned per page.
            next_token: The pagination token from the previous call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/segment-definitions"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("max-results", max_results), param[str | None]("next-token", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSegmentDefinitionsResponse],
            error_mapper=list_segment_definitions_error_mapper,
            request_options=request_options,
        )


class AsyncSegmentDefinitionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_segment_definition(
        self,
        domain_name: str,
        segment_definition_name: str,
        *,
        body: DomainsSegmentDefinitionsRequest | DomainsSegmentDefinitionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSegmentDefinitionResponse, CreateSegmentDefinitionErrorBody]:
        """Creates a segment definition associated to the given domain.

        Args:
            domain_name: The unique name of the domain.
            segment_definition_name: The unique name of the segment definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/segment-definitions/{SegmentDefinitionName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("SegmentDefinitionName", segment_definition_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsSegmentDefinitionsRequest | DomainsSegmentDefinitionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateSegmentDefinitionResponse],
            error_mapper=create_segment_definition_error_mapper,
            request_options=request_options,
        )

    async def delete_segment_definition(
        self,
        domain_name: str,
        segment_definition_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteSegmentDefinitionResponse, DeleteSegmentDefinitionErrorBody]:
        """Deletes a segment definition from the domain.

        Args:
            domain_name: The unique name of the domain.
            segment_definition_name: The unique name of the segment definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/domains/{DomainName}/segment-definitions/{SegmentDefinitionName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("SegmentDefinitionName", segment_definition_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteSegmentDefinitionResponse],
            error_mapper=delete_segment_definition_error_mapper,
            request_options=request_options,
        )

    async def get_segment_definition(
        self,
        domain_name: str,
        segment_definition_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSegmentDefinitionResponse, GetSegmentDefinitionErrorBody]:
        """Gets a segment definition from the domain.

        Args:
            domain_name: The unique name of the domain.
            segment_definition_name: The unique name of the segment definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/segment-definitions/{SegmentDefinitionName}"),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("SegmentDefinitionName", segment_definition_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSegmentDefinitionResponse],
            error_mapper=get_segment_definition_error_mapper,
            request_options=request_options,
        )

    async def list_segment_definitions(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSegmentDefinitionsResponse, ListSegmentDefinitionsErrorBody]:
        """Lists all segment definitions under a domain.

        Args:
            domain_name: The unique identifier of the domain.
            max_results: The maximum number of objects returned per page.
            next_token: The pagination token from the previous call.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/segment-definitions"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("max-results", max_results), param[str | None]("next-token", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSegmentDefinitionsResponse],
            error_mapper=list_segment_definitions_error_mapper,
            request_options=request_options,
        )
