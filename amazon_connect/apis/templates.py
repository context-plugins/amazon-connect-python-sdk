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
from ..errors.create_template_error import CreateTemplateErrorBody, create_template_error_mapper
from ..errors.delete_template_error import DeleteTemplateErrorBody, delete_template_error_mapper
from ..errors.get_profile_object_type_template_error import (
    GetProfileObjectTypeTemplateErrorBody,
    get_profile_object_type_template_error_mapper,
)
from ..errors.get_template_error import GetTemplateErrorBody, get_template_error_mapper
from ..errors.list_profile_object_type_templates_error import (
    ListProfileObjectTypeTemplatesErrorBody,
    list_profile_object_type_templates_error_mapper,
)
from ..errors.update_template_error import UpdateTemplateErrorBody, update_template_error_mapper
from ..models.create_template_response import CreateTemplateResponse
from ..models.domains_templates_request import DomainsTemplatesRequest, DomainsTemplatesRequestDict
from ..models.domains_templates_request_update_template import (
    DomainsTemplatesRequestUpdateTemplate,
    DomainsTemplatesRequestUpdateTemplateDict,
)
from ..models.get_profile_object_type_template_response import GetProfileObjectTypeTemplateResponse
from ..models.get_template_response import GetTemplateResponse
from ..models.list_profile_object_type_templates_response import ListProfileObjectTypeTemplatesResponse
from ..server.server import Server


class Templates:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TemplatesWithRawResponse(client, server, auth)

    def create_template(
        self,
        domain_id: str,
        *,
        body: DomainsTemplatesRequest | DomainsTemplatesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateTemplateResponse:
        """Creates a template in the Cases domain. This template is used to define the case object model (that is, to
        define what data can be captured on cases) in a Cases domain. A template must have a unique name within a
        domain, and it must reference existing field IDs and layout IDs. Additionally, multiple fields with same IDs are
        not allowed within the same Template. A template can be either Active or Inactive, as indicated by its status.
        Inactive templates cannot be used to create cases. Other template APIs are: DeleteTemplate GetTemplate
        ListTemplates UpdateTemplate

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
        return unwrap(self._with_raw_response.create_template(domain_id, body=body, request_options=request_options))

    def delete_template(
        self, domain_id: str, template_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a Cases template. You can delete up to 100 templates per domain. After a Cases template is deleted:
        You can still retrieve the template by calling GetTemplate. You cannot update the template. You cannot create a
        case by using the deleted template. Deleted templates are not included in the ListTemplates response.

        Args:
            domain_id: The unique identifier of the Cases domain.
            template_id: A unique identifier of a template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | CasesAccessDeniedException
                | CasesResourceNotFoundException | CasesConflictException | CasesThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_template(domain_id, template_id, request_options=request_options))

    def get_profile_object_type_template(
        self, template_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetProfileObjectTypeTemplateResponse:
        """Returns the template information for a specific object type. A template is a predefined ProfileObjectType,
        such as “Salesforce-Account” or “Salesforce-Contact.” When a user sends a ProfileObject, using the
        PutProfileObject API, with an ObjectTypeName that matches one of the TemplateIds, it uses the mappings from the
        template.

        Args:
            template_id: A unique identifier for the object template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_profile_object_type_template(template_id, request_options=request_options)
        )

    def get_template(
        self, domain_id: str, template_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetTemplateResponse:
        """Returns the details for the requested template. Other template APIs are: CreateTemplate DeleteTemplate
        ListTemplates UpdateTemplate

        Args:
            domain_id: The unique identifier of the Cases domain.
            template_id: A unique identifier of a template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | CasesAccessDeniedException |
                CasesResourceNotFoundException | CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_template(domain_id, template_id, request_options=request_options))

    def list_profile_object_type_templates(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListProfileObjectTypeTemplatesResponse:
        """Lists all of the template information for object types.

        Args:
            next_token: The pagination token from the previous ListObjectTypeTemplates API call.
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
            self._with_raw_response.list_profile_object_type_templates(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_template(
        self,
        domain_id: str,
        template_id: str,
        *,
        body: DomainsTemplatesRequestUpdateTemplate | DomainsTemplatesRequestUpdateTemplateDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the attributes of an existing template. The template attributes that can be modified include name,
        description, layoutConfiguration, requiredFields, and status. At least one of these attributes must not be null.
        If a null value is provided for a given attribute, that attribute is ignored and its current value is preserved.
        Other template APIs are: CreateTemplate DeleteTemplate GetTemplate ListTemplates

        Args:
            domain_id: The unique identifier of the Cases domain.
            template_id: A unique identifier for the template.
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
            self._with_raw_response.update_template(domain_id, template_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> TemplatesWithRawResponse:
        return self._with_raw_response


class AsyncTemplates:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTemplatesWithRawResponse(client, server, auth)

    async def create_template(
        self,
        domain_id: str,
        *,
        body: DomainsTemplatesRequest | DomainsTemplatesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateTemplateResponse:
        """Creates a template in the Cases domain. This template is used to define the case object model (that is, to
        define what data can be captured on cases) in a Cases domain. A template must have a unique name within a
        domain, and it must reference existing field IDs and layout IDs. Additionally, multiple fields with same IDs are
        not allowed within the same Template. A template can be either Active or Inactive, as indicated by its status.
        Inactive templates cannot be used to create cases. Other template APIs are: DeleteTemplate GetTemplate
        ListTemplates UpdateTemplate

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
            await self._with_raw_response.create_template(domain_id, body=body, request_options=request_options)
        )

    async def delete_template(
        self, domain_id: str, template_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a Cases template. You can delete up to 100 templates per domain. After a Cases template is deleted:
        You can still retrieve the template by calling GetTemplate. You cannot update the template. You cannot create a
        case by using the deleted template. Deleted templates are not included in the ListTemplates response.

        Args:
            domain_id: The unique identifier of the Cases domain.
            template_id: A unique identifier of a template.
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
            await self._with_raw_response.delete_template(domain_id, template_id, request_options=request_options)
        )

    async def get_profile_object_type_template(
        self, template_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetProfileObjectTypeTemplateResponse:
        """Returns the template information for a specific object type. A template is a predefined ProfileObjectType,
        such as “Salesforce-Account” or “Salesforce-Contact.” When a user sends a ProfileObject, using the
        PutProfileObject API, with an ObjectTypeName that matches one of the TemplateIds, it uses the mappings from the
        template.

        Args:
            template_id: A unique identifier for the object template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_profile_object_type_template(template_id, request_options=request_options)
        )

    async def get_template(
        self, domain_id: str, template_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetTemplateResponse:
        """Returns the details for the requested template. Other template APIs are: CreateTemplate DeleteTemplate
        ListTemplates UpdateTemplate

        Args:
            domain_id: The unique identifier of the Cases domain.
            template_id: A unique identifier of a template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | CasesAccessDeniedException |
                CasesResourceNotFoundException | CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_template(domain_id, template_id, request_options=request_options)
        )

    async def list_profile_object_type_templates(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListProfileObjectTypeTemplatesResponse:
        """Lists all of the template information for object types.

        Args:
            next_token: The pagination token from the previous ListObjectTypeTemplates API call.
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
            await self._with_raw_response.list_profile_object_type_templates(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_template(
        self,
        domain_id: str,
        template_id: str,
        *,
        body: DomainsTemplatesRequestUpdateTemplate | DomainsTemplatesRequestUpdateTemplateDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the attributes of an existing template. The template attributes that can be modified include name,
        description, layoutConfiguration, requiredFields, and status. At least one of these attributes must not be null.
        If a null value is provided for a given attribute, that attribute is ignored and its current value is preserved.
        Other template APIs are: CreateTemplate DeleteTemplate GetTemplate ListTemplates

        Args:
            domain_id: The unique identifier of the Cases domain.
            template_id: A unique identifier for the template.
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
            await self._with_raw_response.update_template(
                domain_id, template_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTemplatesWithRawResponse:
        return self._with_raw_response


class TemplatesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_template(
        self,
        domain_id: str,
        *,
        body: DomainsTemplatesRequest | DomainsTemplatesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTemplateResponse, CreateTemplateErrorBody]:
        """Creates a template in the Cases domain. This template is used to define the case object model (that is, to
        define what data can be captured on cases) in a Cases domain. A template must have a unique name within a
        domain, and it must reference existing field IDs and layout IDs. Additionally, multiple fields with same IDs are
        not allowed within the same Template. A template can be either Active or Inactive, as indicated by its status.
        Inactive templates cannot be used to create cases. Other template APIs are: DeleteTemplate GetTemplate
        ListTemplates UpdateTemplate

        Args:
            domain_id: The unique identifier of the Cases domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_case_rules_api("/domains/{domainId}/templates"),
            path_params=[param[str]("domainId", domain_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsTemplatesRequest | DomainsTemplatesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateTemplateResponse],
            error_mapper=create_template_error_mapper,
            request_options=request_options,
        )

    def delete_template(
        self, domain_id: str, template_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteTemplateErrorBody]:
        """Deletes a Cases template. You can delete up to 100 templates per domain. After a Cases template is deleted:
        You can still retrieve the template by calling GetTemplate. You cannot update the template. You cannot create a
        case by using the deleted template. Deleted templates are not included in the ListTemplates response.

        Args:
            domain_id: The unique identifier of the Cases domain.
            template_id: A unique identifier of a template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/templates/{templateId}"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("templateId", template_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_template_error_mapper,
            request_options=request_options,
        )

    def get_profile_object_type_template(
        self, template_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetProfileObjectTypeTemplateResponse, GetProfileObjectTypeTemplateErrorBody]:
        """Returns the template information for a specific object type. A template is a predefined ProfileObjectType,
        such as “Salesforce-Account” or “Salesforce-Contact.” When a user sends a ProfileObject, using the
        PutProfileObject API, with an ObjectTypeName that matches one of the TemplateIds, it uses the mappings from the
        template.

        Args:
            template_id: A unique identifier for the object template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/templates/{TemplateId}"),
            path_params=[param[str]("TemplateId", template_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetProfileObjectTypeTemplateResponse],
            error_mapper=get_profile_object_type_template_error_mapper,
            request_options=request_options,
        )

    def get_template(
        self, domain_id: str, template_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetTemplateResponse, GetTemplateErrorBody]:
        """Returns the details for the requested template. Other template APIs are: CreateTemplate DeleteTemplate
        ListTemplates UpdateTemplate

        Args:
            domain_id: The unique identifier of the Cases domain.
            template_id: A unique identifier of a template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/templates/{templateId}"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("templateId", template_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetTemplateResponse],
            error_mapper=get_template_error_mapper,
            request_options=request_options,
        )

    def list_profile_object_type_templates(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProfileObjectTypeTemplatesResponse, ListProfileObjectTypeTemplatesErrorBody]:
        """Lists all of the template information for object types.

        Args:
            next_token: The pagination token from the previous ListObjectTypeTemplates API call.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/templates"),
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListProfileObjectTypeTemplatesResponse],
            error_mapper=list_profile_object_type_templates_error_mapper,
            request_options=request_options,
        )

    def update_template(
        self,
        domain_id: str,
        template_id: str,
        *,
        body: DomainsTemplatesRequestUpdateTemplate | DomainsTemplatesRequestUpdateTemplateDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateTemplateErrorBody]:
        """Updates the attributes of an existing template. The template attributes that can be modified include name,
        description, layoutConfiguration, requiredFields, and status. At least one of these attributes must not be null.
        If a null value is provided for a given attribute, that attribute is ignored and its current value is preserved.
        Other template APIs are: CreateTemplate DeleteTemplate GetTemplate ListTemplates

        Args:
            domain_id: The unique identifier of the Cases domain.
            template_id: A unique identifier for the template.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/templates/{templateId}"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("templateId", template_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsTemplatesRequestUpdateTemplate | DomainsTemplatesRequestUpdateTemplateDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_template_error_mapper,
            request_options=request_options,
        )


class AsyncTemplatesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_template(
        self,
        domain_id: str,
        *,
        body: DomainsTemplatesRequest | DomainsTemplatesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTemplateResponse, CreateTemplateErrorBody]:
        """Creates a template in the Cases domain. This template is used to define the case object model (that is, to
        define what data can be captured on cases) in a Cases domain. A template must have a unique name within a
        domain, and it must reference existing field IDs and layout IDs. Additionally, multiple fields with same IDs are
        not allowed within the same Template. A template can be either Active or Inactive, as indicated by its status.
        Inactive templates cannot be used to create cases. Other template APIs are: DeleteTemplate GetTemplate
        ListTemplates UpdateTemplate

        Args:
            domain_id: The unique identifier of the Cases domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_case_rules_api("/domains/{domainId}/templates"),
            path_params=[param[str]("domainId", domain_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsTemplatesRequest | DomainsTemplatesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateTemplateResponse],
            error_mapper=create_template_error_mapper,
            request_options=request_options,
        )

    async def delete_template(
        self, domain_id: str, template_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteTemplateErrorBody]:
        """Deletes a Cases template. You can delete up to 100 templates per domain. After a Cases template is deleted:
        You can still retrieve the template by calling GetTemplate. You cannot update the template. You cannot create a
        case by using the deleted template. Deleted templates are not included in the ListTemplates response.

        Args:
            domain_id: The unique identifier of the Cases domain.
            template_id: A unique identifier of a template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/templates/{templateId}"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("templateId", template_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_template_error_mapper,
            request_options=request_options,
        )

    async def get_profile_object_type_template(
        self, template_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetProfileObjectTypeTemplateResponse, GetProfileObjectTypeTemplateErrorBody]:
        """Returns the template information for a specific object type. A template is a predefined ProfileObjectType,
        such as “Salesforce-Account” or “Salesforce-Contact.” When a user sends a ProfileObject, using the
        PutProfileObject API, with an ObjectTypeName that matches one of the TemplateIds, it uses the mappings from the
        template.

        Args:
            template_id: A unique identifier for the object template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/templates/{TemplateId}"),
            path_params=[param[str]("TemplateId", template_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetProfileObjectTypeTemplateResponse],
            error_mapper=get_profile_object_type_template_error_mapper,
            request_options=request_options,
        )

    async def get_template(
        self, domain_id: str, template_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetTemplateResponse, GetTemplateErrorBody]:
        """Returns the details for the requested template. Other template APIs are: CreateTemplate DeleteTemplate
        ListTemplates UpdateTemplate

        Args:
            domain_id: The unique identifier of the Cases domain.
            template_id: A unique identifier of a template.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/templates/{templateId}"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("templateId", template_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetTemplateResponse],
            error_mapper=get_template_error_mapper,
            request_options=request_options,
        )

    async def list_profile_object_type_templates(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListProfileObjectTypeTemplatesResponse, ListProfileObjectTypeTemplatesErrorBody]:
        """Lists all of the template information for object types.

        Args:
            next_token: The pagination token from the previous ListObjectTypeTemplates API call.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/templates"),
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListProfileObjectTypeTemplatesResponse],
            error_mapper=list_profile_object_type_templates_error_mapper,
            request_options=request_options,
        )

    async def update_template(
        self,
        domain_id: str,
        template_id: str,
        *,
        body: DomainsTemplatesRequestUpdateTemplate | DomainsTemplatesRequestUpdateTemplateDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateTemplateErrorBody]:
        """Updates the attributes of an existing template. The template attributes that can be modified include name,
        description, layoutConfiguration, requiredFields, and status. At least one of these attributes must not be null.
        If a null value is provided for a given attribute, that attribute is ignored and its current value is preserved.
        Other template APIs are: CreateTemplate DeleteTemplate GetTemplate ListTemplates

        Args:
            domain_id: The unique identifier of the Cases domain.
            template_id: A unique identifier for the template.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_connect_service_case_rules_api(
                "/domains/{domainId}/templates/{templateId}"
            ),
            path_params=[param[str]("domainId", domain_id), param[str]("templateId", template_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsTemplatesRequestUpdateTemplate | DomainsTemplatesRequestUpdateTemplateDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_template_error_mapper,
            request_options=request_options,
        )
