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
from ..errors.create_calculated_attribute_definition_error import (
    CreateCalculatedAttributeDefinitionErrorBody,
    create_calculated_attribute_definition_error_mapper,
)
from ..errors.delete_calculated_attribute_definition_error import (
    DeleteCalculatedAttributeDefinitionErrorBody,
    delete_calculated_attribute_definition_error_mapper,
)
from ..errors.get_calculated_attribute_definition_error import (
    GetCalculatedAttributeDefinitionErrorBody,
    get_calculated_attribute_definition_error_mapper,
)
from ..errors.get_calculated_attribute_for_profile_error import (
    GetCalculatedAttributeForProfileErrorBody,
    get_calculated_attribute_for_profile_error_mapper,
)
from ..errors.list_calculated_attribute_definitions_error import (
    ListCalculatedAttributeDefinitionsErrorBody,
    list_calculated_attribute_definitions_error_mapper,
)
from ..errors.list_calculated_attributes_for_profile_error import (
    ListCalculatedAttributesForProfileErrorBody,
    list_calculated_attributes_for_profile_error_mapper,
)
from ..errors.update_calculated_attribute_definition_error import (
    UpdateCalculatedAttributeDefinitionErrorBody,
    update_calculated_attribute_definition_error_mapper,
)
from ..models.create_calculated_attribute_definition_response import CreateCalculatedAttributeDefinitionResponse
from ..models.domains_calculated_attributes_request import (
    DomainsCalculatedAttributesRequest,
    DomainsCalculatedAttributesRequestDict,
)
from ..models.domains_calculated_attributes_request_update_calculated_attribute_definition import (
    DomainsCalculatedAttributesRequestUpdateCalculatedAttributeDefinition,
    DomainsCalculatedAttributesRequestUpdateCalculatedAttributeDefinitionDict,
)
from ..models.get_calculated_attribute_definition_response import GetCalculatedAttributeDefinitionResponse
from ..models.get_calculated_attribute_for_profile_response import GetCalculatedAttributeForProfileResponse
from ..models.list_calculated_attribute_definitions_response import ListCalculatedAttributeDefinitionsResponse
from ..models.list_calculated_attributes_for_profile_response import ListCalculatedAttributesForProfileResponse
from ..models.update_calculated_attribute_definition_response import UpdateCalculatedAttributeDefinitionResponse
from ..server.server import Server


class CalculatedAttributes:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CalculatedAttributesWithRawResponse(client, server, auth)

    def create_calculated_attribute_definition(
        self,
        domain_name: str,
        calculated_attribute_name: str,
        *,
        body: DomainsCalculatedAttributesRequest | DomainsCalculatedAttributesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCalculatedAttributeDefinitionResponse:
        """Creates a new calculated attribute definition. After creation, new object data ingested into Customer
        Profiles will be included in the calculated attribute, which can be retrieved for a profile using the
        GetCalculatedAttributeForProfile API. Defining a calculated attribute makes it available for all profiles within
        a domain. Each calculated attribute can only reference one ObjectType and at most, two fields from that
        ObjectType.

        Args:
            domain_name: The unique name of the domain.
            calculated_attribute_name: The unique name of the calculated attribute.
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
            self._with_raw_response.create_calculated_attribute_definition(
                domain_name, calculated_attribute_name, body=body, request_options=request_options
            ),
        )

    def delete_calculated_attribute_definition(
        self, domain_name: str, calculated_attribute_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an existing calculated attribute definition. Note that deleting a default calculated attribute is
        possible, however once deleted, you will be unable to undo that action and will need to recreate it on your own
        using the CreateCalculatedAttributeDefinition API if you want it back.

        Args:
            domain_name: The unique name of the domain.
            calculated_attribute_name: The unique name of the calculated attribute.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_calculated_attribute_definition(
                domain_name, calculated_attribute_name, request_options=request_options
            ),
        )

    def get_calculated_attribute_definition(
        self, domain_name: str, calculated_attribute_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetCalculatedAttributeDefinitionResponse:
        """Provides more information on a calculated attribute definition for Customer Profiles.

        Args:
            domain_name: The unique name of the domain.
            calculated_attribute_name: The unique name of the calculated attribute.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_calculated_attribute_definition(
                domain_name, calculated_attribute_name, request_options=request_options
            ),
        )

    def get_calculated_attribute_for_profile(
        self,
        domain_name: str,
        profile_id: str,
        calculated_attribute_name: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCalculatedAttributeForProfileResponse:
        """Retrieve a calculated attribute for a customer profile.

        Args:
            domain_name: The unique name of the domain.
            profile_id: The unique identifier of a customer profile.
            calculated_attribute_name: The unique name of the calculated attribute.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_calculated_attribute_for_profile(
                domain_name, profile_id, calculated_attribute_name, request_options=request_options
            ),
        )

    def list_calculated_attribute_definitions(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCalculatedAttributeDefinitionsResponse:
        """Lists calculated attribute definitions for Customer Profiles

        Args:
            domain_name: The unique name of the domain.
            next_token: The pagination token from the previous call to ListCalculatedAttributeDefinitions.
            max_results: The maximum number of calculated attribute definitions returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_calculated_attribute_definitions(
                domain_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_calculated_attributes_for_profile(
        self,
        domain_name: str,
        profile_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCalculatedAttributesForProfileResponse:
        """Retrieve a list of calculated attributes for a customer profile.

        Args:
            domain_name: The unique name of the domain.
            profile_id: The unique identifier of a customer profile.
            next_token: The pagination token from the previous call to ListCalculatedAttributesForProfile.
            max_results: The maximum number of calculated attributes returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_calculated_attributes_for_profile(
                domain_name, profile_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_calculated_attribute_definition(
        self,
        domain_name: str,
        calculated_attribute_name: str,
        *,
        body: (
            DomainsCalculatedAttributesRequestUpdateCalculatedAttributeDefinition
            | DomainsCalculatedAttributesRequestUpdateCalculatedAttributeDefinitionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateCalculatedAttributeDefinitionResponse:
        """Updates an existing calculated attribute definition. When updating the Conditions, note that increasing the
        date range of a calculated attribute will not trigger inclusion of historical data greater than the current date
        range.

        Args:
            domain_name: The unique name of the domain.
            calculated_attribute_name: The unique name of the calculated attribute.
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
            self._with_raw_response.update_calculated_attribute_definition(
                domain_name, calculated_attribute_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> CalculatedAttributesWithRawResponse:
        return self._with_raw_response


class AsyncCalculatedAttributes:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCalculatedAttributesWithRawResponse(client, server, auth)

    async def create_calculated_attribute_definition(
        self,
        domain_name: str,
        calculated_attribute_name: str,
        *,
        body: DomainsCalculatedAttributesRequest | DomainsCalculatedAttributesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCalculatedAttributeDefinitionResponse:
        """Creates a new calculated attribute definition. After creation, new object data ingested into Customer
        Profiles will be included in the calculated attribute, which can be retrieved for a profile using the
        GetCalculatedAttributeForProfile API. Defining a calculated attribute makes it available for all profiles within
        a domain. Each calculated attribute can only reference one ObjectType and at most, two fields from that
        ObjectType.

        Args:
            domain_name: The unique name of the domain.
            calculated_attribute_name: The unique name of the calculated attribute.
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
            await self._with_raw_response.create_calculated_attribute_definition(
                domain_name, calculated_attribute_name, body=body, request_options=request_options
            ),
        )

    async def delete_calculated_attribute_definition(
        self,
        domain_name: str,
        calculated_attribute_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes an existing calculated attribute definition. Note that deleting a default calculated attribute is
        possible, however once deleted, you will be unable to undo that action and will need to recreate it on your own
        using the CreateCalculatedAttributeDefinition API if you want it back.

        Args:
            domain_name: The unique name of the domain.
            calculated_attribute_name: The unique name of the calculated attribute.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_calculated_attribute_definition(
                domain_name, calculated_attribute_name, request_options=request_options
            ),
        )

    async def get_calculated_attribute_definition(
        self,
        domain_name: str,
        calculated_attribute_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCalculatedAttributeDefinitionResponse:
        """Provides more information on a calculated attribute definition for Customer Profiles.

        Args:
            domain_name: The unique name of the domain.
            calculated_attribute_name: The unique name of the calculated attribute.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_calculated_attribute_definition(
                domain_name, calculated_attribute_name, request_options=request_options
            ),
        )

    async def get_calculated_attribute_for_profile(
        self,
        domain_name: str,
        profile_id: str,
        calculated_attribute_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCalculatedAttributeForProfileResponse:
        """Retrieve a calculated attribute for a customer profile.

        Args:
            domain_name: The unique name of the domain.
            profile_id: The unique identifier of a customer profile.
            calculated_attribute_name: The unique name of the calculated attribute.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_calculated_attribute_for_profile(
                domain_name, profile_id, calculated_attribute_name, request_options=request_options
            ),
        )

    async def list_calculated_attribute_definitions(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCalculatedAttributeDefinitionsResponse:
        """Lists calculated attribute definitions for Customer Profiles

        Args:
            domain_name: The unique name of the domain.
            next_token: The pagination token from the previous call to ListCalculatedAttributeDefinitions.
            max_results: The maximum number of calculated attribute definitions returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_calculated_attribute_definitions(
                domain_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_calculated_attributes_for_profile(
        self,
        domain_name: str,
        profile_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCalculatedAttributesForProfileResponse:
        """Retrieve a list of calculated attributes for a customer profile.

        Args:
            domain_name: The unique name of the domain.
            profile_id: The unique identifier of a customer profile.
            next_token: The pagination token from the previous call to ListCalculatedAttributesForProfile.
            max_results: The maximum number of calculated attributes returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_calculated_attributes_for_profile(
                domain_name, profile_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_calculated_attribute_definition(
        self,
        domain_name: str,
        calculated_attribute_name: str,
        *,
        body: (
            DomainsCalculatedAttributesRequestUpdateCalculatedAttributeDefinition
            | DomainsCalculatedAttributesRequestUpdateCalculatedAttributeDefinitionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateCalculatedAttributeDefinitionResponse:
        """Updates an existing calculated attribute definition. When updating the Conditions, note that increasing the
        date range of a calculated attribute will not trigger inclusion of historical data greater than the current date
        range.

        Args:
            domain_name: The unique name of the domain.
            calculated_attribute_name: The unique name of the calculated attribute.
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
            await self._with_raw_response.update_calculated_attribute_definition(
                domain_name, calculated_attribute_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCalculatedAttributesWithRawResponse:
        return self._with_raw_response


class CalculatedAttributesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_calculated_attribute_definition(
        self,
        domain_name: str,
        calculated_attribute_name: str,
        *,
        body: DomainsCalculatedAttributesRequest | DomainsCalculatedAttributesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCalculatedAttributeDefinitionResponse, CreateCalculatedAttributeDefinitionErrorBody]:
        """Creates a new calculated attribute definition. After creation, new object data ingested into Customer
        Profiles will be included in the calculated attribute, which can be retrieved for a profile using the
        GetCalculatedAttributeForProfile API. Defining a calculated attribute makes it available for all profiles within
        a domain. Each calculated attribute can only reference one ObjectType and at most, two fields from that
        ObjectType.

        Args:
            domain_name: The unique name of the domain.
            calculated_attribute_name: The unique name of the calculated attribute.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary(
                "/domains/{DomainName}/calculated-attributes/{CalculatedAttributeName}"
            ),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("CalculatedAttributeName", calculated_attribute_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsCalculatedAttributesRequest | DomainsCalculatedAttributesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCalculatedAttributeDefinitionResponse],
            error_mapper=create_calculated_attribute_definition_error_mapper,
            request_options=request_options,
        )

    def delete_calculated_attribute_definition(
        self, domain_name: str, calculated_attribute_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCalculatedAttributeDefinitionErrorBody]:
        """Deletes an existing calculated attribute definition. Note that deleting a default calculated attribute is
        possible, however once deleted, you will be unable to undo that action and will need to recreate it on your own
        using the CreateCalculatedAttributeDefinition API if you want it back.

        Args:
            domain_name: The unique name of the domain.
            calculated_attribute_name: The unique name of the calculated attribute.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary(
                "/domains/{DomainName}/calculated-attributes/{CalculatedAttributeName}"
            ),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("CalculatedAttributeName", calculated_attribute_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_calculated_attribute_definition_error_mapper,
            request_options=request_options,
        )

    def get_calculated_attribute_definition(
        self, domain_name: str, calculated_attribute_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetCalculatedAttributeDefinitionResponse, GetCalculatedAttributeDefinitionErrorBody]:
        """Provides more information on a calculated attribute definition for Customer Profiles.

        Args:
            domain_name: The unique name of the domain.
            calculated_attribute_name: The unique name of the calculated attribute.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary(
                "/domains/{DomainName}/calculated-attributes/{CalculatedAttributeName}"
            ),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("CalculatedAttributeName", calculated_attribute_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCalculatedAttributeDefinitionResponse],
            error_mapper=get_calculated_attribute_definition_error_mapper,
            request_options=request_options,
        )

    def get_calculated_attribute_for_profile(
        self,
        domain_name: str,
        profile_id: str,
        calculated_attribute_name: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCalculatedAttributeForProfileResponse, GetCalculatedAttributeForProfileErrorBody]:
        """Retrieve a calculated attribute for a customer profile.

        Args:
            domain_name: The unique name of the domain.
            profile_id: The unique identifier of a customer profile.
            calculated_attribute_name: The unique name of the calculated attribute.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary(
                "/domains/{DomainName}/profile/{ProfileId}/calculated-attributes/{CalculatedAttributeName}"
            ),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("ProfileId", profile_id),
                param[str]("CalculatedAttributeName", calculated_attribute_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCalculatedAttributeForProfileResponse],
            error_mapper=get_calculated_attribute_for_profile_error_mapper,
            request_options=request_options,
        )

    def list_calculated_attribute_definitions(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCalculatedAttributeDefinitionsResponse, ListCalculatedAttributeDefinitionsErrorBody]:
        """Lists calculated attribute definitions for Customer Profiles

        Args:
            domain_name: The unique name of the domain.
            next_token: The pagination token from the previous call to ListCalculatedAttributeDefinitions.
            max_results: The maximum number of calculated attribute definitions returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/calculated-attributes"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCalculatedAttributeDefinitionsResponse],
            error_mapper=list_calculated_attribute_definitions_error_mapper,
            request_options=request_options,
        )

    def list_calculated_attributes_for_profile(
        self,
        domain_name: str,
        profile_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCalculatedAttributesForProfileResponse, ListCalculatedAttributesForProfileErrorBody]:
        """Retrieve a list of calculated attributes for a customer profile.

        Args:
            domain_name: The unique name of the domain.
            profile_id: The unique identifier of a customer profile.
            next_token: The pagination token from the previous call to ListCalculatedAttributesForProfile.
            max_results: The maximum number of calculated attributes returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/profile/{ProfileId}/calculated-attributes"),
            path_params=[param[str]("DomainName", domain_name), param[str]("ProfileId", profile_id)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCalculatedAttributesForProfileResponse],
            error_mapper=list_calculated_attributes_for_profile_error_mapper,
            request_options=request_options,
        )

    def update_calculated_attribute_definition(
        self,
        domain_name: str,
        calculated_attribute_name: str,
        *,
        body: (
            DomainsCalculatedAttributesRequestUpdateCalculatedAttributeDefinition
            | DomainsCalculatedAttributesRequestUpdateCalculatedAttributeDefinitionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCalculatedAttributeDefinitionResponse, UpdateCalculatedAttributeDefinitionErrorBody]:
        """Updates an existing calculated attribute definition. When updating the Conditions, note that increasing the
        date range of a calculated attribute will not trigger inclusion of historical data greater than the current date
        range.

        Args:
            domain_name: The unique name of the domain.
            calculated_attribute_name: The unique name of the calculated attribute.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary(
                "/domains/{DomainName}/calculated-attributes/{CalculatedAttributeName}"
            ),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("CalculatedAttributeName", calculated_attribute_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DomainsCalculatedAttributesRequestUpdateCalculatedAttributeDefinition
                    | DomainsCalculatedAttributesRequestUpdateCalculatedAttributeDefinitionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateCalculatedAttributeDefinitionResponse],
            error_mapper=update_calculated_attribute_definition_error_mapper,
            request_options=request_options,
        )


class AsyncCalculatedAttributesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_calculated_attribute_definition(
        self,
        domain_name: str,
        calculated_attribute_name: str,
        *,
        body: DomainsCalculatedAttributesRequest | DomainsCalculatedAttributesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCalculatedAttributeDefinitionResponse, CreateCalculatedAttributeDefinitionErrorBody]:
        """Creates a new calculated attribute definition. After creation, new object data ingested into Customer
        Profiles will be included in the calculated attribute, which can be retrieved for a profile using the
        GetCalculatedAttributeForProfile API. Defining a calculated attribute makes it available for all profiles within
        a domain. Each calculated attribute can only reference one ObjectType and at most, two fields from that
        ObjectType.

        Args:
            domain_name: The unique name of the domain.
            calculated_attribute_name: The unique name of the calculated attribute.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary(
                "/domains/{DomainName}/calculated-attributes/{CalculatedAttributeName}"
            ),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("CalculatedAttributeName", calculated_attribute_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsCalculatedAttributesRequest | DomainsCalculatedAttributesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCalculatedAttributeDefinitionResponse],
            error_mapper=create_calculated_attribute_definition_error_mapper,
            request_options=request_options,
        )

    async def delete_calculated_attribute_definition(
        self,
        domain_name: str,
        calculated_attribute_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteCalculatedAttributeDefinitionErrorBody]:
        """Deletes an existing calculated attribute definition. Note that deleting a default calculated attribute is
        possible, however once deleted, you will be unable to undo that action and will need to recreate it on your own
        using the CreateCalculatedAttributeDefinition API if you want it back.

        Args:
            domain_name: The unique name of the domain.
            calculated_attribute_name: The unique name of the calculated attribute.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary(
                "/domains/{DomainName}/calculated-attributes/{CalculatedAttributeName}"
            ),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("CalculatedAttributeName", calculated_attribute_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_calculated_attribute_definition_error_mapper,
            request_options=request_options,
        )

    async def get_calculated_attribute_definition(
        self,
        domain_name: str,
        calculated_attribute_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCalculatedAttributeDefinitionResponse, GetCalculatedAttributeDefinitionErrorBody]:
        """Provides more information on a calculated attribute definition for Customer Profiles.

        Args:
            domain_name: The unique name of the domain.
            calculated_attribute_name: The unique name of the calculated attribute.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary(
                "/domains/{DomainName}/calculated-attributes/{CalculatedAttributeName}"
            ),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("CalculatedAttributeName", calculated_attribute_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCalculatedAttributeDefinitionResponse],
            error_mapper=get_calculated_attribute_definition_error_mapper,
            request_options=request_options,
        )

    async def get_calculated_attribute_for_profile(
        self,
        domain_name: str,
        profile_id: str,
        calculated_attribute_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCalculatedAttributeForProfileResponse, GetCalculatedAttributeForProfileErrorBody]:
        """Retrieve a calculated attribute for a customer profile.

        Args:
            domain_name: The unique name of the domain.
            profile_id: The unique identifier of a customer profile.
            calculated_attribute_name: The unique name of the calculated attribute.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary(
                "/domains/{DomainName}/profile/{ProfileId}/calculated-attributes/{CalculatedAttributeName}"
            ),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("ProfileId", profile_id),
                param[str]("CalculatedAttributeName", calculated_attribute_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCalculatedAttributeForProfileResponse],
            error_mapper=get_calculated_attribute_for_profile_error_mapper,
            request_options=request_options,
        )

    async def list_calculated_attribute_definitions(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCalculatedAttributeDefinitionsResponse, ListCalculatedAttributeDefinitionsErrorBody]:
        """Lists calculated attribute definitions for Customer Profiles

        Args:
            domain_name: The unique name of the domain.
            next_token: The pagination token from the previous call to ListCalculatedAttributeDefinitions.
            max_results: The maximum number of calculated attribute definitions returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/calculated-attributes"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCalculatedAttributeDefinitionsResponse],
            error_mapper=list_calculated_attribute_definitions_error_mapper,
            request_options=request_options,
        )

    async def list_calculated_attributes_for_profile(
        self,
        domain_name: str,
        profile_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCalculatedAttributesForProfileResponse, ListCalculatedAttributesForProfileErrorBody]:
        """Retrieve a list of calculated attributes for a customer profile.

        Args:
            domain_name: The unique name of the domain.
            profile_id: The unique identifier of a customer profile.
            next_token: The pagination token from the previous call to ListCalculatedAttributesForProfile.
            max_results: The maximum number of calculated attributes returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/profile/{ProfileId}/calculated-attributes"),
            path_params=[param[str]("DomainName", domain_name), param[str]("ProfileId", profile_id)],
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCalculatedAttributesForProfileResponse],
            error_mapper=list_calculated_attributes_for_profile_error_mapper,
            request_options=request_options,
        )

    async def update_calculated_attribute_definition(
        self,
        domain_name: str,
        calculated_attribute_name: str,
        *,
        body: (
            DomainsCalculatedAttributesRequestUpdateCalculatedAttributeDefinition
            | DomainsCalculatedAttributesRequestUpdateCalculatedAttributeDefinitionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateCalculatedAttributeDefinitionResponse, UpdateCalculatedAttributeDefinitionErrorBody]:
        """Updates an existing calculated attribute definition. When updating the Conditions, note that increasing the
        date range of a calculated attribute will not trigger inclusion of historical data greater than the current date
        range.

        Args:
            domain_name: The unique name of the domain.
            calculated_attribute_name: The unique name of the calculated attribute.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary(
                "/domains/{DomainName}/calculated-attributes/{CalculatedAttributeName}"
            ),
            path_params=[
                param[str]("DomainName", domain_name),
                param[str]("CalculatedAttributeName", calculated_attribute_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DomainsCalculatedAttributesRequestUpdateCalculatedAttributeDefinition
                    | DomainsCalculatedAttributesRequestUpdateCalculatedAttributeDefinitionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateCalculatedAttributeDefinitionResponse],
            error_mapper=update_calculated_attribute_definition_error_mapper,
            request_options=request_options,
        )
