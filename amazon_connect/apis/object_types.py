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
from ..errors.delete_profile_object_type_error import (
    DeleteProfileObjectTypeErrorBody,
    delete_profile_object_type_error_mapper,
)
from ..errors.get_profile_object_type_error import GetProfileObjectTypeErrorBody, get_profile_object_type_error_mapper
from ..errors.list_profile_object_types_error import (
    ListProfileObjectTypesErrorBody,
    list_profile_object_types_error_mapper,
)
from ..errors.put_profile_object_type_error import PutProfileObjectTypeErrorBody, put_profile_object_type_error_mapper
from ..models.delete_profile_object_type_response import DeleteProfileObjectTypeResponse
from ..models.domains_object_types_request import DomainsObjectTypesRequest, DomainsObjectTypesRequestDict
from ..models.get_profile_object_type_response import GetProfileObjectTypeResponse
from ..models.list_profile_object_types_response import ListProfileObjectTypesResponse
from ..models.put_profile_object_type_response import PutProfileObjectTypeResponse
from ..server.server import Server


class ObjectTypes:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ObjectTypesWithRawResponse(client, server, auth)

    def delete_profile_object_type(
        self, domain_name: str, object_type_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteProfileObjectTypeResponse:
        """Removes a ProfileObjectType from a specific domain as well as removes all the ProfileObjects of that type. It
        also disables integrations from this specific ProfileObjectType. In addition, it scrubs all of the fields of the
        standard profile that were populated from this ProfileObjectType.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The name of the profile object type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_profile_object_type(
                domain_name, object_type_name, request_options=request_options
            ),
        )

    def get_profile_object_type(
        self, domain_name: str, object_type_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetProfileObjectTypeResponse:
        """Returns the object types for a specific domain.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The name of the profile object type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_profile_object_type(
                domain_name, object_type_name, request_options=request_options
            ),
        )

    def list_profile_object_types(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListProfileObjectTypesResponse:
        """Lists all of the templates available within the service.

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
            self._with_raw_response.list_profile_object_types(
                domain_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def put_profile_object_type(
        self,
        domain_name: str,
        object_type_name: str,
        *,
        body: DomainsObjectTypesRequest | DomainsObjectTypesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutProfileObjectTypeResponse:
        """Defines a ProfileObjectType. To add or remove tags on an existing ObjectType, see TagResource/UntagResource.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The name of the profile object type.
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
            self._with_raw_response.put_profile_object_type(
                domain_name, object_type_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ObjectTypesWithRawResponse:
        return self._with_raw_response


class AsyncObjectTypes:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncObjectTypesWithRawResponse(client, server, auth)

    async def delete_profile_object_type(
        self, domain_name: str, object_type_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteProfileObjectTypeResponse:
        """Removes a ProfileObjectType from a specific domain as well as removes all the ProfileObjects of that type. It
        also disables integrations from this specific ProfileObjectType. In addition, it scrubs all of the fields of the
        standard profile that were populated from this ProfileObjectType.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The name of the profile object type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_profile_object_type(
                domain_name, object_type_name, request_options=request_options
            ),
        )

    async def get_profile_object_type(
        self, domain_name: str, object_type_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetProfileObjectTypeResponse:
        """Returns the object types for a specific domain.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The name of the profile object type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_profile_object_type(
                domain_name, object_type_name, request_options=request_options
            ),
        )

    async def list_profile_object_types(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListProfileObjectTypesResponse:
        """Lists all of the templates available within the service.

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
            await self._with_raw_response.list_profile_object_types(
                domain_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def put_profile_object_type(
        self,
        domain_name: str,
        object_type_name: str,
        *,
        body: DomainsObjectTypesRequest | DomainsObjectTypesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutProfileObjectTypeResponse:
        """Defines a ProfileObjectType. To add or remove tags on an existing ObjectType, see TagResource/UntagResource.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The name of the profile object type.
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
            await self._with_raw_response.put_profile_object_type(
                domain_name, object_type_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncObjectTypesWithRawResponse:
        return self._with_raw_response


class ObjectTypesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_profile_object_type(
        self, domain_name: str, object_type_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteProfileObjectTypeResponse, DeleteProfileObjectTypeErrorBody]:
        """Removes a ProfileObjectType from a specific domain as well as removes all the ProfileObjects of that type. It
        also disables integrations from this specific ProfileObjectType. In addition, it scrubs all of the fields of the
        standard profile that were populated from this ProfileObjectType.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The name of the profile object type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/domains/{DomainName}/object-types/{ObjectTypeName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("ObjectTypeName", object_type_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteProfileObjectTypeResponse],
            error_mapper=delete_profile_object_type_error_mapper,
            request_options=request_options,
        )

    def get_profile_object_type(
        self, domain_name: str, object_type_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetProfileObjectTypeResponse, GetProfileObjectTypeErrorBody]:
        """Returns the object types for a specific domain.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The name of the profile object type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/object-types/{ObjectTypeName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("ObjectTypeName", object_type_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetProfileObjectTypeResponse],
            error_mapper=get_profile_object_type_error_mapper,
            request_options=request_options,
        )

    def list_profile_object_types(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProfileObjectTypesResponse, ListProfileObjectTypesErrorBody]:
        """Lists all of the templates available within the service.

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
            url_template=self._server.secondary("/domains/{DomainName}/object-types"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListProfileObjectTypesResponse],
            error_mapper=list_profile_object_types_error_mapper,
            request_options=request_options,
        )

    def put_profile_object_type(
        self,
        domain_name: str,
        object_type_name: str,
        *,
        body: DomainsObjectTypesRequest | DomainsObjectTypesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutProfileObjectTypeResponse, PutProfileObjectTypeErrorBody]:
        """Defines a ProfileObjectType. To add or remove tags on an existing ObjectType, see TagResource/UntagResource.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The name of the profile object type.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}/object-types/{ObjectTypeName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("ObjectTypeName", object_type_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsObjectTypesRequest | DomainsObjectTypesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutProfileObjectTypeResponse],
            error_mapper=put_profile_object_type_error_mapper,
            request_options=request_options,
        )


class AsyncObjectTypesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_profile_object_type(
        self, domain_name: str, object_type_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteProfileObjectTypeResponse, DeleteProfileObjectTypeErrorBody]:
        """Removes a ProfileObjectType from a specific domain as well as removes all the ProfileObjects of that type. It
        also disables integrations from this specific ProfileObjectType. In addition, it scrubs all of the fields of the
        standard profile that were populated from this ProfileObjectType.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The name of the profile object type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/domains/{DomainName}/object-types/{ObjectTypeName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("ObjectTypeName", object_type_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteProfileObjectTypeResponse],
            error_mapper=delete_profile_object_type_error_mapper,
            request_options=request_options,
        )

    async def get_profile_object_type(
        self, domain_name: str, object_type_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetProfileObjectTypeResponse, GetProfileObjectTypeErrorBody]:
        """Returns the object types for a specific domain.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The name of the profile object type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/object-types/{ObjectTypeName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("ObjectTypeName", object_type_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetProfileObjectTypeResponse],
            error_mapper=get_profile_object_type_error_mapper,
            request_options=request_options,
        )

    async def list_profile_object_types(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProfileObjectTypesResponse, ListProfileObjectTypesErrorBody]:
        """Lists all of the templates available within the service.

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
            url_template=self._server.secondary("/domains/{DomainName}/object-types"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListProfileObjectTypesResponse],
            error_mapper=list_profile_object_types_error_mapper,
            request_options=request_options,
        )

    async def put_profile_object_type(
        self,
        domain_name: str,
        object_type_name: str,
        *,
        body: DomainsObjectTypesRequest | DomainsObjectTypesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutProfileObjectTypeResponse, PutProfileObjectTypeErrorBody]:
        """Defines a ProfileObjectType. To add or remove tags on an existing ObjectType, see TagResource/UntagResource.

        Args:
            domain_name: The unique name of the domain.
            object_type_name: The name of the profile object type.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}/object-types/{ObjectTypeName}"),
            path_params=[param[str]("DomainName", domain_name), param[str]("ObjectTypeName", object_type_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsObjectTypesRequest | DomainsObjectTypesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutProfileObjectTypeResponse],
            error_mapper=put_profile_object_type_error_mapper,
            request_options=request_options,
        )
