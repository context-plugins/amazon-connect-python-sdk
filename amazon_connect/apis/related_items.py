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
from ..errors.create_related_item_error import CreateRelatedItemErrorBody, create_related_item_error_mapper
from ..errors.delete_related_item_error import DeleteRelatedItemErrorBody, delete_related_item_error_mapper
from ..errors.update_related_item_error import UpdateRelatedItemErrorBody, update_related_item_error_mapper
from ..models.create_related_item_response import CreateRelatedItemResponse
from ..models.domains_cases_related_items_related_item_id_request import (
    DomainsCasesRelatedItemsRelatedItemIdRequest,
    DomainsCasesRelatedItemsRelatedItemIdRequestDict,
)
from ..models.domains_cases_related_items_request import (
    DomainsCasesRelatedItemsRequest,
    DomainsCasesRelatedItemsRequestDict,
)
from ..models.update_related_item_response import UpdateRelatedItemResponse
from ..server.server import Server


class RelatedItems:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RelatedItemsWithRawResponse(client, server, auth)

    def create_related_item(
        self,
        domain_id: str,
        case_id: str,
        *,
        body: DomainsCasesRelatedItemsRequest | DomainsCasesRelatedItemsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateRelatedItemResponse:
        """Creates a related item (comments, tasks, and contacts) and associates it with a case. There's a quota for the
        number of fields allowed in a Custom type related item. See Connect Customer Cases quotas. Use cases Following
        are examples of related items that you may want to associate with a case: Related contacts, such as calls,
        chats, emails tasks Comments, for agent notes SLAs, to capture target resolution goals Cases, to capture related
        Connect Customer Cases Files, such as policy documentation or customer-provided attachments Custom related
        items, which provide flexibility for you to define related items that such as bookings, orders, products,
        notices, and more Important things to know If you are associating a contact to a case by passing in Contact for
        a type, you must have DescribeContact permission on the ARN of the contact that you provide in
        content.contact.contactArn. A Related Item is a resource that is associated with a case. It may or may not have
        an external identifier linking it to an external resource (for example, a contactArn). All Related Items have
        their own internal identifier, the relatedItemArn. Examples of related items include comments and contacts. If
        you pr

        Args:
            domain_id: The unique identifier of the Cases domain.
            case_id: A unique identifier of the case.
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
            self._with_raw_response.create_related_item(domain_id, case_id, body=body, request_options=request_options)
        )

    def delete_related_item(
        self, domain_id: str, case_id: str, related_item_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the related item resource under a case. This API cannot be used on a FILE type related attachment. To
        delete this type of file, use the DeleteAttachedFile API If the case is the secondary case of a merge that is
        running, the request fails with a ConflictException. For more information, see StartMergeCases.

        Args:
            domain_id: A unique identifier of the Cases domain.
            case_id: A unique identifier of the case.
            related_item_id: A unique identifier of a related item.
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
            self._with_raw_response.delete_related_item(
                domain_id, case_id, related_item_id, request_options=request_options
            ),
        )

    def update_related_item(
        self,
        domain_id: str,
        case_id: str,
        related_item_id: str,
        *,
        body: (
            DomainsCasesRelatedItemsRelatedItemIdRequest | DomainsCasesRelatedItemsRelatedItemIdRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateRelatedItemResponse:
        """Updates the content of a related item associated with a case. The following related item types are supported:
        Comment - Update the text content of an existing comment Custom - Update the fields of a custom related item.
        You can add, modify, and remove fields from a custom related item. There's a quota for the number of fields
        allowed in a Custom type related item. See Connect Customer Cases quotas. Important things to know When updating
        a Custom related item, all existing and new fields, and their associated values should be included in the
        request. Fields not included as part of this request will be removed. If you provide a value for
        performedBy.userArn, you must also have DescribeUser permission on the ARN of the user that you provide. System
        case fields cannot be used in a custom related item. If the case is the secondary case of a merge that is
        running, the request fails with a ConflictException. For more information, see StartMergeCases. Endpoints: See
        Connect Customer endpoints and quotas.

        Args:
            domain_id: The unique identifier of the Cases domain.
            case_id: A unique identifier of the case.
            related_item_id: Unique identifier of a related item.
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
            self._with_raw_response.update_related_item(
                domain_id, case_id, related_item_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> RelatedItemsWithRawResponse:
        return self._with_raw_response


class AsyncRelatedItems:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRelatedItemsWithRawResponse(client, server, auth)

    async def create_related_item(
        self,
        domain_id: str,
        case_id: str,
        *,
        body: DomainsCasesRelatedItemsRequest | DomainsCasesRelatedItemsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateRelatedItemResponse:
        """Creates a related item (comments, tasks, and contacts) and associates it with a case. There's a quota for the
        number of fields allowed in a Custom type related item. See Connect Customer Cases quotas. Use cases Following
        are examples of related items that you may want to associate with a case: Related contacts, such as calls,
        chats, emails tasks Comments, for agent notes SLAs, to capture target resolution goals Cases, to capture related
        Connect Customer Cases Files, such as policy documentation or customer-provided attachments Custom related
        items, which provide flexibility for you to define related items that such as bookings, orders, products,
        notices, and more Important things to know If you are associating a contact to a case by passing in Contact for
        a type, you must have DescribeContact permission on the ARN of the contact that you provide in
        content.contact.contactArn. A Related Item is a resource that is associated with a case. It may or may not have
        an external identifier linking it to an external resource (for example, a contactArn). All Related Items have
        their own internal identifier, the relatedItemArn. Examples of related items include comments and contacts. If
        you pr

        Args:
            domain_id: The unique identifier of the Cases domain.
            case_id: A unique identifier of the case.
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
            await self._with_raw_response.create_related_item(
                domain_id, case_id, body=body, request_options=request_options
            ),
        )

    async def delete_related_item(
        self,
        domain_id: str,
        case_id: str,
        related_item_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the related item resource under a case. This API cannot be used on a FILE type related attachment. To
        delete this type of file, use the DeleteAttachedFile API If the case is the secondary case of a merge that is
        running, the request fails with a ConflictException. For more information, see StartMergeCases.

        Args:
            domain_id: A unique identifier of the Cases domain.
            case_id: A unique identifier of the case.
            related_item_id: A unique identifier of a related item.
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
            await self._with_raw_response.delete_related_item(
                domain_id, case_id, related_item_id, request_options=request_options
            ),
        )

    async def update_related_item(
        self,
        domain_id: str,
        case_id: str,
        related_item_id: str,
        *,
        body: (
            DomainsCasesRelatedItemsRelatedItemIdRequest | DomainsCasesRelatedItemsRelatedItemIdRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateRelatedItemResponse:
        """Updates the content of a related item associated with a case. The following related item types are supported:
        Comment - Update the text content of an existing comment Custom - Update the fields of a custom related item.
        You can add, modify, and remove fields from a custom related item. There's a quota for the number of fields
        allowed in a Custom type related item. See Connect Customer Cases quotas. Important things to know When updating
        a Custom related item, all existing and new fields, and their associated values should be included in the
        request. Fields not included as part of this request will be removed. If you provide a value for
        performedBy.userArn, you must also have DescribeUser permission on the ARN of the user that you provide. System
        case fields cannot be used in a custom related item. If the case is the secondary case of a merge that is
        running, the request fails with a ConflictException. For more information, see StartMergeCases. Endpoints: See
        Connect Customer endpoints and quotas.

        Args:
            domain_id: The unique identifier of the Cases domain.
            case_id: A unique identifier of the case.
            related_item_id: Unique identifier of a related item.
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
            await self._with_raw_response.update_related_item(
                domain_id, case_id, related_item_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRelatedItemsWithRawResponse:
        return self._with_raw_response


class RelatedItemsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_related_item(
        self,
        domain_id: str,
        case_id: str,
        *,
        body: DomainsCasesRelatedItemsRequest | DomainsCasesRelatedItemsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRelatedItemResponse, CreateRelatedItemErrorBody]:
        """Creates a related item (comments, tasks, and contacts) and associates it with a case. There's a quota for the
        number of fields allowed in a Custom type related item. See Connect Customer Cases quotas. Use cases Following
        are examples of related items that you may want to associate with a case: Related contacts, such as calls,
        chats, emails tasks Comments, for agent notes SLAs, to capture target resolution goals Cases, to capture related
        Connect Customer Cases Files, such as policy documentation or customer-provided attachments Custom related
        items, which provide flexibility for you to define related items that such as bookings, orders, products,
        notices, and more Important things to know If you are associating a contact to a case by passing in Contact for
        a type, you must have DescribeContact permission on the ARN of the contact that you provide in
        content.contact.contactArn. A Related Item is a resource that is associated with a case. It may or may not have
        an external identifier linking it to an external resource (for example, a contactArn). All Related Items have
        their own internal identifier, the relatedItemArn. Examples of related items include comments and contacts. If
        you pr

        Args:
            domain_id: The unique identifier of the Cases domain.
            case_id: A unique identifier of the case.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/cases/{caseId}/related-items/"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("caseId", case_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsCasesRelatedItemsRequest | DomainsCasesRelatedItemsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateRelatedItemResponse],
            error_mapper=create_related_item_error_mapper,
            request_options=request_options,
        )

    def delete_related_item(
        self, domain_id: str, case_id: str, related_item_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteRelatedItemErrorBody]:
        """Deletes the related item resource under a case. This API cannot be used on a FILE type related attachment. To
        delete this type of file, use the DeleteAttachedFile API If the case is the secondary case of a merge that is
        running, the request fails with a ConflictException. For more information, see StartMergeCases.

        Args:
            domain_id: A unique identifier of the Cases domain.
            case_id: A unique identifier of the case.
            related_item_id: A unique identifier of a related item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/cases/{caseId}/related-items/{relatedItemId}"
            ),
            path_params=[
                param[str]("domainId", domain_id),
                param[str]("caseId", case_id),
                param[str]("relatedItemId", related_item_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_related_item_error_mapper,
            request_options=request_options,
        )

    def update_related_item(
        self,
        domain_id: str,
        case_id: str,
        related_item_id: str,
        *,
        body: (
            DomainsCasesRelatedItemsRelatedItemIdRequest | DomainsCasesRelatedItemsRelatedItemIdRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRelatedItemResponse, UpdateRelatedItemErrorBody]:
        """Updates the content of a related item associated with a case. The following related item types are supported:
        Comment - Update the text content of an existing comment Custom - Update the fields of a custom related item.
        You can add, modify, and remove fields from a custom related item. There's a quota for the number of fields
        allowed in a Custom type related item. See Connect Customer Cases quotas. Important things to know When updating
        a Custom related item, all existing and new fields, and their associated values should be included in the
        request. Fields not included as part of this request will be removed. If you provide a value for
        performedBy.userArn, you must also have DescribeUser permission on the ARN of the user that you provide. System
        case fields cannot be used in a custom related item. If the case is the secondary case of a merge that is
        running, the request fails with a ConflictException. For more information, see StartMergeCases. Endpoints: See
        Connect Customer endpoints and quotas.

        Args:
            domain_id: The unique identifier of the Cases domain.
            case_id: A unique identifier of the case.
            related_item_id: Unique identifier of a related item.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/cases/{caseId}/related-items/{relatedItemId}"
            ),
            path_params=[
                param[str]("domainId", domain_id),
                param[str]("caseId", case_id),
                param[str]("relatedItemId", related_item_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DomainsCasesRelatedItemsRelatedItemIdRequest | DomainsCasesRelatedItemsRelatedItemIdRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateRelatedItemResponse],
            error_mapper=update_related_item_error_mapper,
            request_options=request_options,
        )


class AsyncRelatedItemsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_related_item(
        self,
        domain_id: str,
        case_id: str,
        *,
        body: DomainsCasesRelatedItemsRequest | DomainsCasesRelatedItemsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateRelatedItemResponse, CreateRelatedItemErrorBody]:
        """Creates a related item (comments, tasks, and contacts) and associates it with a case. There's a quota for the
        number of fields allowed in a Custom type related item. See Connect Customer Cases quotas. Use cases Following
        are examples of related items that you may want to associate with a case: Related contacts, such as calls,
        chats, emails tasks Comments, for agent notes SLAs, to capture target resolution goals Cases, to capture related
        Connect Customer Cases Files, such as policy documentation or customer-provided attachments Custom related
        items, which provide flexibility for you to define related items that such as bookings, orders, products,
        notices, and more Important things to know If you are associating a contact to a case by passing in Contact for
        a type, you must have DescribeContact permission on the ARN of the contact that you provide in
        content.contact.contactArn. A Related Item is a resource that is associated with a case. It may or may not have
        an external identifier linking it to an external resource (for example, a contactArn). All Related Items have
        their own internal identifier, the relatedItemArn. Examples of related items include comments and contacts. If
        you pr

        Args:
            domain_id: The unique identifier of the Cases domain.
            case_id: A unique identifier of the case.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/cases/{caseId}/related-items/"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("caseId", case_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsCasesRelatedItemsRequest | DomainsCasesRelatedItemsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateRelatedItemResponse],
            error_mapper=create_related_item_error_mapper,
            request_options=request_options,
        )

    async def delete_related_item(
        self,
        domain_id: str,
        case_id: str,
        related_item_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteRelatedItemErrorBody]:
        """Deletes the related item resource under a case. This API cannot be used on a FILE type related attachment. To
        delete this type of file, use the DeleteAttachedFile API If the case is the secondary case of a merge that is
        running, the request fails with a ConflictException. For more information, see StartMergeCases.

        Args:
            domain_id: A unique identifier of the Cases domain.
            case_id: A unique identifier of the case.
            related_item_id: A unique identifier of a related item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/cases/{caseId}/related-items/{relatedItemId}"
            ),
            path_params=[
                param[str]("domainId", domain_id),
                param[str]("caseId", case_id),
                param[str]("relatedItemId", related_item_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_related_item_error_mapper,
            request_options=request_options,
        )

    async def update_related_item(
        self,
        domain_id: str,
        case_id: str,
        related_item_id: str,
        *,
        body: (
            DomainsCasesRelatedItemsRelatedItemIdRequest | DomainsCasesRelatedItemsRelatedItemIdRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRelatedItemResponse, UpdateRelatedItemErrorBody]:
        """Updates the content of a related item associated with a case. The following related item types are supported:
        Comment - Update the text content of an existing comment Custom - Update the fields of a custom related item.
        You can add, modify, and remove fields from a custom related item. There's a quota for the number of fields
        allowed in a Custom type related item. See Connect Customer Cases quotas. Important things to know When updating
        a Custom related item, all existing and new fields, and their associated values should be included in the
        request. Fields not included as part of this request will be removed. If you provide a value for
        performedBy.userArn, you must also have DescribeUser permission on the ARN of the user that you provide. System
        case fields cannot be used in a custom related item. If the case is the secondary case of a merge that is
        running, the request fails with a ConflictException. For more information, see StartMergeCases. Endpoints: See
        Connect Customer endpoints and quotas.

        Args:
            domain_id: The unique identifier of the Cases domain.
            case_id: A unique identifier of the case.
            related_item_id: Unique identifier of a related item.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/cases/{caseId}/related-items/{relatedItemId}"
            ),
            path_params=[
                param[str]("domainId", domain_id),
                param[str]("caseId", case_id),
                param[str]("relatedItemId", related_item_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DomainsCasesRelatedItemsRelatedItemIdRequest | DomainsCasesRelatedItemsRelatedItemIdRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateRelatedItemResponse],
            error_mapper=update_related_item_error_mapper,
            request_options=request_options,
        )
