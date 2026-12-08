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
from ..errors.delete_domain_object_type_error import (
    DeleteDomainObjectTypeErrorBody,
    delete_domain_object_type_error_mapper,
)
from ..errors.get_domain_object_type_error import GetDomainObjectTypeErrorBody, get_domain_object_type_error_mapper
from ..errors.list_domain_object_types_error import (
    ListDomainObjectTypesErrorBody,
    list_domain_object_types_error_mapper,
)
from ..errors.put_domain_object_type_error import PutDomainObjectTypeErrorBody, put_domain_object_type_error_mapper
from ..models.domains_domain_object_types_request import (
    DomainsDomainObjectTypesRequest,
    DomainsDomainObjectTypesRequestDict,
)
from ..models.get_domain_object_type_response import GetDomainObjectTypeResponse
from ..models.list_domain_object_types_response import ListDomainObjectTypesResponse
from ..models.put_domain_object_type_response import PutDomainObjectTypeResponse
from ..server.server import Server


class DomainObjectTypes:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DomainObjectTypesWithRawResponse(client, server, auth)

    def delete_domain_object_type(
        self, domain_name: str, object_type_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete a DomainObjectType for the given Domain and ObjectType name.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The unique name of the domain object type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_domain_object_type(
                domain_name, object_type_name, request_options=request_options
            ),
        )

    def get_domain_object_type(
        self, domain_name: str, object_type_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDomainObjectTypeResponse:
        """Return a DomainObjectType for the input Domain and ObjectType names.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The unique name of the domain object type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_domain_object_type(
                domain_name, object_type_name, request_options=request_options
            ),
        )

    def list_domain_object_types(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDomainObjectTypesResponse:
        """List all DomainObjectType(s) in a Customer Profiles domain.

        Args:
            domain_name: The unique name of the domain.
            max_results: The maximum number of domain object types returned per page.
            next_token: The pagination token from the previous call to ListDomainObjectTypes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_domain_object_types(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def put_domain_object_type(
        self,
        domain_name: str,
        object_type_name: str,
        *,
        body: DomainsDomainObjectTypesRequest | DomainsDomainObjectTypesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutDomainObjectTypeResponse:
        """Create/Update a DomainObjectType in a Customer Profiles domain. To create a new DomainObjectType, Data Store
        needs to be enabled on the Domain.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The unique name of the domain object type.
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
            self._with_raw_response.put_domain_object_type(
                domain_name, object_type_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DomainObjectTypesWithRawResponse:
        return self._with_raw_response


class AsyncDomainObjectTypes:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDomainObjectTypesWithRawResponse(client, server, auth)

    async def delete_domain_object_type(
        self, domain_name: str, object_type_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete a DomainObjectType for the given Domain and ObjectType name.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The unique name of the domain object type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_domain_object_type(
                domain_name, object_type_name, request_options=request_options
            ),
        )

    async def get_domain_object_type(
        self, domain_name: str, object_type_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDomainObjectTypeResponse:
        """Return a DomainObjectType for the input Domain and ObjectType names.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The unique name of the domain object type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_domain_object_type(
                domain_name, object_type_name, request_options=request_options
            ),
        )

    async def list_domain_object_types(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDomainObjectTypesResponse:
        """List all DomainObjectType(s) in a Customer Profiles domain.

        Args:
            domain_name: The unique name of the domain.
            max_results: The maximum number of domain object types returned per page.
            next_token: The pagination token from the previous call to ListDomainObjectTypes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_domain_object_types(
                domain_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def put_domain_object_type(
        self,
        domain_name: str,
        object_type_name: str,
        *,
        body: DomainsDomainObjectTypesRequest | DomainsDomainObjectTypesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutDomainObjectTypeResponse:
        """Create/Update a DomainObjectType in a Customer Profiles domain. To create a new DomainObjectType, Data Store
        needs to be enabled on the Domain.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The unique name of the domain object type.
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
            await self._with_raw_response.put_domain_object_type(
                domain_name, object_type_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDomainObjectTypesWithRawResponse:
        return self._with_raw_response


class DomainObjectTypesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_domain_object_type(
        self, domain_name: str, object_type_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDomainObjectTypeErrorBody]:
        """Delete a DomainObjectType for the given Domain and ObjectType name.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The unique name of the domain object type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/domains/{DomainName}/domain-object-types/{ObjectTypeName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("ObjectTypeName", object_type_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_domain_object_type_error_mapper,
            request_options=request_options,
        )

    def get_domain_object_type(
        self, domain_name: str, object_type_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDomainObjectTypeResponse, GetDomainObjectTypeErrorBody]:
        """Return a DomainObjectType for the input Domain and ObjectType names.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The unique name of the domain object type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/domain-object-types/{ObjectTypeName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("ObjectTypeName", object_type_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDomainObjectTypeResponse],
            error_mapper=get_domain_object_type_error_mapper,
            request_options=request_options,
        )

    def list_domain_object_types(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDomainObjectTypesResponse, ListDomainObjectTypesErrorBody]:
        """List all DomainObjectType(s) in a Customer Profiles domain.

        Args:
            domain_name: The unique name of the domain.
            max_results: The maximum number of domain object types returned per page.
            next_token: The pagination token from the previous call to ListDomainObjectTypes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/domain-object-types"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("max-results", max_results), param[str | None]("next-token", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDomainObjectTypesResponse],
            error_mapper=list_domain_object_types_error_mapper,
            request_options=request_options,
        )

    def put_domain_object_type(
        self,
        domain_name: str,
        object_type_name: str,
        *,
        body: DomainsDomainObjectTypesRequest | DomainsDomainObjectTypesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutDomainObjectTypeResponse, PutDomainObjectTypeErrorBody]:
        """Create/Update a DomainObjectType in a Customer Profiles domain. To create a new DomainObjectType, Data Store
        needs to be enabled on the Domain.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The unique name of the domain object type.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}/domain-object-types/{ObjectTypeName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("ObjectTypeName", object_type_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsDomainObjectTypesRequest | DomainsDomainObjectTypesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutDomainObjectTypeResponse],
            error_mapper=put_domain_object_type_error_mapper,
            request_options=request_options,
        )


class AsyncDomainObjectTypesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_domain_object_type(
        self, domain_name: str, object_type_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDomainObjectTypeErrorBody]:
        """Delete a DomainObjectType for the given Domain and ObjectType name.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The unique name of the domain object type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/domains/{DomainName}/domain-object-types/{ObjectTypeName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("ObjectTypeName", object_type_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_domain_object_type_error_mapper,
            request_options=request_options,
        )

    async def get_domain_object_type(
        self, domain_name: str, object_type_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDomainObjectTypeResponse, GetDomainObjectTypeErrorBody]:
        """Return a DomainObjectType for the input Domain and ObjectType names.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The unique name of the domain object type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/domain-object-types/{ObjectTypeName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("ObjectTypeName", object_type_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDomainObjectTypeResponse],
            error_mapper=get_domain_object_type_error_mapper,
            request_options=request_options,
        )

    async def list_domain_object_types(
        self,
        domain_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDomainObjectTypesResponse, ListDomainObjectTypesErrorBody]:
        """List all DomainObjectType(s) in a Customer Profiles domain.

        Args:
            domain_name: The unique name of the domain.
            max_results: The maximum number of domain object types returned per page.
            next_token: The pagination token from the previous call to ListDomainObjectTypes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/domain-object-types"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[int | None]("max-results", max_results), param[str | None]("next-token", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDomainObjectTypesResponse],
            error_mapper=list_domain_object_types_error_mapper,
            request_options=request_options,
        )

    async def put_domain_object_type(
        self,
        domain_name: str,
        object_type_name: str,
        *,
        body: DomainsDomainObjectTypesRequest | DomainsDomainObjectTypesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutDomainObjectTypeResponse, PutDomainObjectTypeErrorBody]:
        """Create/Update a DomainObjectType in a Customer Profiles domain. To create a new DomainObjectType, Data Store
        needs to be enabled on the Domain.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The unique name of the domain object type.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}/domain-object-types/{ObjectTypeName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("ObjectTypeName", object_type_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsDomainObjectTypesRequest | DomainsDomainObjectTypesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutDomainObjectTypeResponse],
            error_mapper=put_domain_object_type_error_mapper,
            request_options=request_options,
        )
