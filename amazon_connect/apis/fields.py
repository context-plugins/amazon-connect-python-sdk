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
from ..errors.create_field_error import CreateFieldErrorBody, create_field_error_mapper
from ..errors.delete_field_error import DeleteFieldErrorBody, delete_field_error_mapper
from ..errors.update_field_error import UpdateFieldErrorBody, update_field_error_mapper
from ..models.create_field_response import CreateFieldResponse
from ..models.domains_fields_request import DomainsFieldsRequest, DomainsFieldsRequestDict
from ..models.domains_fields_request_update_field import (
    DomainsFieldsRequestUpdateField,
    DomainsFieldsRequestUpdateFieldDict,
)
from ..server.server import Server


class Fields:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FieldsWithRawResponse(client, server, auth)

    def create_field(
        self,
        domain_id: str,
        *,
        body: DomainsFieldsRequest | DomainsFieldsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateFieldResponse:
        """Creates a field in the Cases domain. This field is used to define the case object model (that is, defines
        what data can be captured on cases) in a Cases domain.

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
        return unwrap(self._with_raw_response.create_field(domain_id, body=body, request_options=request_options))

    def delete_field(
        self, domain_id: str, field_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a field from a Cases template. After a field is deleted: You can still retrieve the field by calling
        BatchGetField. You cannot update a deleted field by calling UpdateField; it throws a ValidationException.
        Deleted fields are not included in the ListFields response. Calling CreateCase with a deleted field throws a
        ValidationException denoting which field identifiers in the request have been deleted. Calling GetCase with a
        deleted field identifier returns the deleted field's value if one exists. Calling UpdateCase with a deleted
        field ID throws a ValidationException if the case does not already contain a value for the deleted field.
        Otherwise it succeeds, allowing you to update or remove (using emptyValue: {}) the field's value from the case.
        GetTemplate does not return field IDs for deleted fields. GetLayout does not return field IDs for deleted
        fields. Calling SearchCases with the deleted field ID as a filter returns any cases that have a value for the
        deleted field that matches the filter criteria. Calling SearchCases with a searchTerm value that matches a
        deleted field's value on a case returns the case in the response. Calling BatchPutFieldOptions with a deleted
        field I

        Args:
            domain_id: The unique identifier of the Cases domain.
            field_id: Unique identifier of the field.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | CasesServiceQuotaExceededException | CasesAccessDeniedException | CasesResourceNotFoundException |
                CasesConflictException | CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_field(domain_id, field_id, request_options=request_options))

    def update_field(
        self,
        domain_id: str,
        field_id: str,
        *,
        body: DomainsFieldsRequestUpdateField | DomainsFieldsRequestUpdateFieldDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the properties of an existing field.

        Args:
            domain_id: The unique identifier of the Cases domain.
            field_id: The unique identifier of a field.
            body: The request body.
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
            self._with_raw_response.update_field(domain_id, field_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> FieldsWithRawResponse:
        return self._with_raw_response


class AsyncFields:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFieldsWithRawResponse(client, server, auth)

    async def create_field(
        self,
        domain_id: str,
        *,
        body: DomainsFieldsRequest | DomainsFieldsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateFieldResponse:
        """Creates a field in the Cases domain. This field is used to define the case object model (that is, defines
        what data can be captured on cases) in a Cases domain.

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
        return unwrap(await self._with_raw_response.create_field(domain_id, body=body, request_options=request_options))

    async def delete_field(
        self, domain_id: str, field_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a field from a Cases template. After a field is deleted: You can still retrieve the field by calling
        BatchGetField. You cannot update a deleted field by calling UpdateField; it throws a ValidationException.
        Deleted fields are not included in the ListFields response. Calling CreateCase with a deleted field throws a
        ValidationException denoting which field identifiers in the request have been deleted. Calling GetCase with a
        deleted field identifier returns the deleted field's value if one exists. Calling UpdateCase with a deleted
        field ID throws a ValidationException if the case does not already contain a value for the deleted field.
        Otherwise it succeeds, allowing you to update or remove (using emptyValue: {}) the field's value from the case.
        GetTemplate does not return field IDs for deleted fields. GetLayout does not return field IDs for deleted
        fields. Calling SearchCases with the deleted field ID as a filter returns any cases that have a value for the
        deleted field that matches the filter criteria. Calling SearchCases with a searchTerm value that matches a
        deleted field's value on a case returns the case in the response. Calling BatchPutFieldOptions with a deleted
        field I

        Args:
            domain_id: The unique identifier of the Cases domain.
            field_id: Unique identifier of the field.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | CasesServiceQuotaExceededException | CasesAccessDeniedException | CasesResourceNotFoundException |
                CasesConflictException | CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_field(domain_id, field_id, request_options=request_options))

    async def update_field(
        self,
        domain_id: str,
        field_id: str,
        *,
        body: DomainsFieldsRequestUpdateField | DomainsFieldsRequestUpdateFieldDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the properties of an existing field.

        Args:
            domain_id: The unique identifier of the Cases domain.
            field_id: The unique identifier of a field.
            body: The request body.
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
            await self._with_raw_response.update_field(domain_id, field_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncFieldsWithRawResponse:
        return self._with_raw_response


class FieldsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_field(
        self,
        domain_id: str,
        *,
        body: DomainsFieldsRequest | DomainsFieldsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFieldResponse, CreateFieldErrorBody]:
        """Creates a field in the Cases domain. This field is used to define the case object model (that is, defines
        what data can be captured on cases) in a Cases domain.

        Args:
            domain_id: The unique identifier of the Cases domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_case_rules_api("/domains/{domainId}/fields"),
            path_params=[param[str]("domainId", domain_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsFieldsRequest | DomainsFieldsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateFieldResponse],
            error_mapper=create_field_error_mapper,
            request_options=request_options,
        )

    def delete_field(
        self, domain_id: str, field_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteFieldErrorBody]:
        """Deletes a field from a Cases template. After a field is deleted: You can still retrieve the field by calling
        BatchGetField. You cannot update a deleted field by calling UpdateField; it throws a ValidationException.
        Deleted fields are not included in the ListFields response. Calling CreateCase with a deleted field throws a
        ValidationException denoting which field identifiers in the request have been deleted. Calling GetCase with a
        deleted field identifier returns the deleted field's value if one exists. Calling UpdateCase with a deleted
        field ID throws a ValidationException if the case does not already contain a value for the deleted field.
        Otherwise it succeeds, allowing you to update or remove (using emptyValue: {}) the field's value from the case.
        GetTemplate does not return field IDs for deleted fields. GetLayout does not return field IDs for deleted
        fields. Calling SearchCases with the deleted field ID as a filter returns any cases that have a value for the
        deleted field that matches the filter criteria. Calling SearchCases with a searchTerm value that matches a
        deleted field's value on a case returns the case in the response. Calling BatchPutFieldOptions with a deleted
        field I

        Args:
            domain_id: The unique identifier of the Cases domain.
            field_id: Unique identifier of the field.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/fields/{fieldId}"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("fieldId", field_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_field_error_mapper,
            request_options=request_options,
        )

    def update_field(
        self,
        domain_id: str,
        field_id: str,
        *,
        body: DomainsFieldsRequestUpdateField | DomainsFieldsRequestUpdateFieldDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateFieldErrorBody]:
        """Updates the properties of an existing field.

        Args:
            domain_id: The unique identifier of the Cases domain.
            field_id: The unique identifier of a field.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/fields/{fieldId}"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("fieldId", field_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsFieldsRequestUpdateField | DomainsFieldsRequestUpdateFieldDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_field_error_mapper,
            request_options=request_options,
        )


class AsyncFieldsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_field(
        self,
        domain_id: str,
        *,
        body: DomainsFieldsRequest | DomainsFieldsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFieldResponse, CreateFieldErrorBody]:
        """Creates a field in the Cases domain. This field is used to define the case object model (that is, defines
        what data can be captured on cases) in a Cases domain.

        Args:
            domain_id: The unique identifier of the Cases domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_case_rules_api("/domains/{domainId}/fields"),
            path_params=[param[str]("domainId", domain_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsFieldsRequest | DomainsFieldsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateFieldResponse],
            error_mapper=create_field_error_mapper,
            request_options=request_options,
        )

    async def delete_field(
        self, domain_id: str, field_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteFieldErrorBody]:
        """Deletes a field from a Cases template. After a field is deleted: You can still retrieve the field by calling
        BatchGetField. You cannot update a deleted field by calling UpdateField; it throws a ValidationException.
        Deleted fields are not included in the ListFields response. Calling CreateCase with a deleted field throws a
        ValidationException denoting which field identifiers in the request have been deleted. Calling GetCase with a
        deleted field identifier returns the deleted field's value if one exists. Calling UpdateCase with a deleted
        field ID throws a ValidationException if the case does not already contain a value for the deleted field.
        Otherwise it succeeds, allowing you to update or remove (using emptyValue: {}) the field's value from the case.
        GetTemplate does not return field IDs for deleted fields. GetLayout does not return field IDs for deleted
        fields. Calling SearchCases with the deleted field ID as a filter returns any cases that have a value for the
        deleted field that matches the filter criteria. Calling SearchCases with a searchTerm value that matches a
        deleted field's value on a case returns the case in the response. Calling BatchPutFieldOptions with a deleted
        field I

        Args:
            domain_id: The unique identifier of the Cases domain.
            field_id: Unique identifier of the field.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/fields/{fieldId}"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("fieldId", field_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_field_error_mapper,
            request_options=request_options,
        )

    async def update_field(
        self,
        domain_id: str,
        field_id: str,
        *,
        body: DomainsFieldsRequestUpdateField | DomainsFieldsRequestUpdateFieldDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateFieldErrorBody]:
        """Updates the properties of an existing field.

        Args:
            domain_id: The unique identifier of the Cases domain.
            field_id: The unique identifier of a field.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/fields/{fieldId}"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("fieldId", field_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsFieldsRequestUpdateField | DomainsFieldsRequestUpdateFieldDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_field_error_mapper,
            request_options=request_options,
        )
