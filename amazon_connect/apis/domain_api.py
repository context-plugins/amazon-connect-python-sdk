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
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_domain_amazon_connect_service_domain_api_error import (
    CreateDomainAmazonConnectServiceDomainApiErrorBody,
    create_domain_amazon_connect_service_domain_api_error_mapper,
)
from ..errors.create_domain_amazon_connect_service_domain_api_variant_athcqd_error import (
    CreateDomainAmazonConnectServiceDomainApiVariantAthcqdErrorBody,
    create_domain_amazon_connect_service_domain_api_variant_athcqd_error_mapper,
)
from ..errors.create_domain_error import CreateDomainErrorBody, create_domain_error_mapper
from ..errors.delete_domain_amazon_connect_service_domain_api_error import (
    DeleteDomainAmazonConnectServiceDomainApiErrorBody,
    delete_domain_amazon_connect_service_domain_api_error_mapper,
)
from ..errors.delete_domain_amazon_connect_service_domain_api_post_error import (
    DeleteDomainAmazonConnectServiceDomainApiPostErrorBody,
    delete_domain_amazon_connect_service_domain_api_post_error_mapper,
)
from ..errors.delete_domain_error import DeleteDomainErrorBody, delete_domain_error_mapper
from ..errors.describe_domain_error import DescribeDomainErrorBody, describe_domain_error_mapper
from ..errors.get_domain_amazon_connect_service_domain_api_error import (
    GetDomainAmazonConnectServiceDomainApiErrorBody,
    get_domain_amazon_connect_service_domain_api_error_mapper,
)
from ..errors.get_domain_error import GetDomainErrorBody, get_domain_error_mapper
from ..errors.list_domains_amazon_connect_service_domain_api_error import (
    ListDomainsAmazonConnectServiceDomainApiErrorBody,
    list_domains_amazon_connect_service_domain_api_error_mapper,
)
from ..errors.list_domains_error import ListDomainsErrorBody, list_domains_error_mapper
from ..errors.update_domain_amazon_connect_service_domain_api_error import (
    UpdateDomainAmazonConnectServiceDomainApiErrorBody,
    update_domain_amazon_connect_service_domain_api_error_mapper,
)
from ..errors.update_domain_error import UpdateDomainErrorBody, update_domain_error_mapper
from ..models.create_domain_response import CreateDomainResponse
from ..models.domains_request import DomainsRequest, DomainsRequestDict
from ..models.domains_request_create_domain import DomainsRequestCreateDomain, DomainsRequestCreateDomainDict
from ..models.domains_request_update_domain import DomainsRequestUpdateDomain, DomainsRequestUpdateDomainDict
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_delete_domain import XAmzTargetDeleteDomainOrStr
from ..models.enums.x_amz_target_describe_domain import XAmzTargetDescribeDomainOrStr
from ..models.enums.x_amz_target_list_domains import XAmzTargetListDomainsOrStr
from ..models.enums.x_amz_target_update_domain import XAmzTargetUpdateDomainOrStr
from ..models.get_domain_response import GetDomainResponse
from ..models.profile_create_domain_response import ProfileCreateDomainResponse
from ..models.profile_delete_domain_response import ProfileDeleteDomainResponse
from ..models.profile_get_domain_response import ProfileGetDomainResponse
from ..models.profile_list_domains_response import ProfileListDomainsResponse
from ..models.update_domain_response import UpdateDomainResponse
from ..server.server import Server


class DomainApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DomainApiWithRawResponse(client, server, auth)

    def create_domain(
        self,
        *,
        body: DomainsRequest | DomainsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDomainResponse:
        """Creates a domain, which is a container for all case data, such as cases, fields, templates and layouts. Each
        Connect Customer instance can be associated with only one Cases domain. This will not associate your connect
        instance to Cases domain. Instead, use the Connect Customer CreateIntegrationAssociation API. You need specific
        IAM permissions to successfully associate the Cases domain. For more information, see Onboard to Cases.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                CasesServiceQuotaExceededException | CasesAccessDeniedException | CasesConflictException |
                CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_domain(body=body, request_options=request_options))

    def create_domain_amazon_connect_service_domain_api(
        self,
        domain_name: str,
        *,
        body: DomainsRequestCreateDomain | DomainsRequestCreateDomainDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ProfileCreateDomainResponse:
        """Creates a domain, which is a container for all customer data, such as customer profile attributes, object
        types, profile keys, and encryption keys. You can create multiple domains, and each domain can have multiple
        third-party integrations. Each Connect Customer instance can be associated with only one domain. Multiple
        Connect Customer instances can be associated with one domain. Use this API or UpdateDomain to enable identity
        resolution: set Matching to true. To prevent cross-service impersonation when you call this API, see
        Cross-service confused deputy prevention for sample policies that you should apply. It is not possible to
        associate a Customer Profiles domain with an Amazon Connect Instance directly from the API. If you would like to
        create a domain and associate a Customer Profiles domain, use the Amazon Connect admin website. For more
        information, see Enable Customer Profiles. Each Amazon Connect instance can be associated with only one domain.
        Multiple Amazon Connect instances can be associated with one domain.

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
            self._with_raw_response.create_domain_amazon_connect_service_domain_api(
                domain_name, body=body, request_options=request_options
            ),
        )

    def create_domain_amazon_connect_service_domain_api_variant_athcqd(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a domain that contains all Amazon Connect Voice ID data, such as speakers, fraudsters, customer
        audio, and voiceprints. Every domain is created with a default watchlist that fraudsters can be a part of.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_domain_amazon_connect_service_domain_api_variant_athcqd(
                x_amz_target, request_options=request_options
            ),
        )

    def delete_domain(self, domain_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Deletes a Cases domain. After deleting your domain you must disassociate the deleted domain from your Connect
        Customer instance with another API call before being able to use Cases again with this Connect Customer
        instance. See DeleteIntegrationAssociation.

        Args:
            domain_id: The unique identifier of the Cases domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | CasesAccessDeniedException
                | CasesResourceNotFoundException | CasesConflictException | CasesThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_domain(domain_id, request_options=request_options))

    def delete_domain_amazon_connect_service_domain_api(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ProfileDeleteDomainResponse:
        """Deletes a specific domain and all of its customer data, such as customer profile attributes and their related
        objects.

        Args:
            domain_name: The unique name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_domain_amazon_connect_service_domain_api(
                domain_name, request_options=request_options
            ),
        )

    def delete_domain_amazon_connect_service_domain_api_post(
        self, x_amz_target: XAmzTargetDeleteDomainOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified domain from Voice ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_domain_amazon_connect_service_domain_api_post(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_domain(
        self, x_amz_target: XAmzTargetDescribeDomainOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes the specified domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_domain(x_amz_target, request_options=request_options))

    def get_domain(self, domain_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetDomainResponse:
        """Returns information about a specific domain if it exists.

        Args:
            domain_id: The unique identifier of the Cases domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | CasesAccessDeniedException |
                CasesResourceNotFoundException | CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_domain(domain_id, request_options=request_options))

    def get_domain_amazon_connect_service_domain_api(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ProfileGetDomainResponse:
        """Returns information about a specific domain.

        Args:
            domain_name: The unique name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_domain_amazon_connect_service_domain_api(
                domain_name, request_options=request_options
            ),
        )

    def list_domains(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ProfileListDomainsResponse:
        """Returns a list of all the domains for an AWS account that have been created.

        Args:
            next_token: The pagination token from the previous ListDomain API call.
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
            self._with_raw_response.list_domains(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_domains_amazon_connect_service_domain_api(
        self, x_amz_target: XAmzTargetListDomainsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all the domains in the Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.list_domains_amazon_connect_service_domain_api(
                x_amz_target, request_options=request_options
            ),
        )

    def update_domain(
        self,
        domain_name: str,
        *,
        body: DomainsRequestUpdateDomain | DomainsRequestUpdateDomainDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateDomainResponse:
        """Updates the properties of a domain, including creating or selecting a dead letter queue or an encryption key.
        After a domain is created, the name can’t be changed. Use this API or CreateDomain to enable identity
        resolution: set Matching to true. To prevent cross-service impersonation when you call this API, see
        Cross-service confused deputy prevention for sample policies that you should apply. To add or remove tags on an
        existing Domain, see TagResource/UntagResource.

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
        return unwrap(self._with_raw_response.update_domain(domain_name, body=body, request_options=request_options))

    def update_domain_amazon_connect_service_domain_api(
        self, x_amz_target: XAmzTargetUpdateDomainOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the specified domain. This API has clobber behavior, and clears and replaces all attributes. If an
        optional field, such as 'Description' is not provided, it is removed from the domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_domain_amazon_connect_service_domain_api(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DomainApiWithRawResponse:
        return self._with_raw_response


class AsyncDomainApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDomainApiWithRawResponse(client, server, auth)

    async def create_domain(
        self,
        *,
        body: DomainsRequest | DomainsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDomainResponse:
        """Creates a domain, which is a container for all case data, such as cases, fields, templates and layouts. Each
        Connect Customer instance can be associated with only one Cases domain. This will not associate your connect
        instance to Cases domain. Instead, use the Connect Customer CreateIntegrationAssociation API. You need specific
        IAM permissions to successfully associate the Cases domain. For more information, see Onboard to Cases.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                CasesServiceQuotaExceededException | CasesAccessDeniedException | CasesConflictException |
                CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_domain(body=body, request_options=request_options))

    async def create_domain_amazon_connect_service_domain_api(
        self,
        domain_name: str,
        *,
        body: DomainsRequestCreateDomain | DomainsRequestCreateDomainDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ProfileCreateDomainResponse:
        """Creates a domain, which is a container for all customer data, such as customer profile attributes, object
        types, profile keys, and encryption keys. You can create multiple domains, and each domain can have multiple
        third-party integrations. Each Connect Customer instance can be associated with only one domain. Multiple
        Connect Customer instances can be associated with one domain. Use this API or UpdateDomain to enable identity
        resolution: set Matching to true. To prevent cross-service impersonation when you call this API, see
        Cross-service confused deputy prevention for sample policies that you should apply. It is not possible to
        associate a Customer Profiles domain with an Amazon Connect Instance directly from the API. If you would like to
        create a domain and associate a Customer Profiles domain, use the Amazon Connect admin website. For more
        information, see Enable Customer Profiles. Each Amazon Connect instance can be associated with only one domain.
        Multiple Amazon Connect instances can be associated with one domain.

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
            await self._with_raw_response.create_domain_amazon_connect_service_domain_api(
                domain_name, body=body, request_options=request_options
            ),
        )

    async def create_domain_amazon_connect_service_domain_api_variant_athcqd(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a domain that contains all Amazon Connect Voice ID data, such as speakers, fraudsters, customer
        audio, and voiceprints. Every domain is created with a default watchlist that fraudsters can be a part of.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_domain_amazon_connect_service_domain_api_variant_athcqd(
                x_amz_target, request_options=request_options
            ),
        )

    async def delete_domain(
        self, domain_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a Cases domain. After deleting your domain you must disassociate the deleted domain from your Connect
        Customer instance with another API call before being able to use Cases again with this Connect Customer
        instance. See DeleteIntegrationAssociation.

        Args:
            domain_id: The unique identifier of the Cases domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | CasesAccessDeniedException
                | CasesResourceNotFoundException | CasesConflictException | CasesThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_domain(domain_id, request_options=request_options))

    async def delete_domain_amazon_connect_service_domain_api(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ProfileDeleteDomainResponse:
        """Deletes a specific domain and all of its customer data, such as customer profile attributes and their related
        objects.

        Args:
            domain_name: The unique name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_domain_amazon_connect_service_domain_api(
                domain_name, request_options=request_options
            ),
        )

    async def delete_domain_amazon_connect_service_domain_api_post(
        self, x_amz_target: XAmzTargetDeleteDomainOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified domain from Voice ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_domain_amazon_connect_service_domain_api_post(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_domain(
        self, x_amz_target: XAmzTargetDescribeDomainOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Describes the specified domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_domain(x_amz_target, request_options=request_options))

    async def get_domain(
        self, domain_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDomainResponse:
        """Returns information about a specific domain if it exists.

        Args:
            domain_id: The unique identifier of the Cases domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | CasesAccessDeniedException |
                CasesResourceNotFoundException | CasesThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_domain(domain_id, request_options=request_options))

    async def get_domain_amazon_connect_service_domain_api(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ProfileGetDomainResponse:
        """Returns information about a specific domain.

        Args:
            domain_name: The unique name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_domain_amazon_connect_service_domain_api(
                domain_name, request_options=request_options
            ),
        )

    async def list_domains(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ProfileListDomainsResponse:
        """Returns a list of all the domains for an AWS account that have been created.

        Args:
            next_token: The pagination token from the previous ListDomain API call.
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
            await self._with_raw_response.list_domains(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_domains_amazon_connect_service_domain_api(
        self, x_amz_target: XAmzTargetListDomainsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists all the domains in the Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_domains_amazon_connect_service_domain_api(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_domain(
        self,
        domain_name: str,
        *,
        body: DomainsRequestUpdateDomain | DomainsRequestUpdateDomainDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateDomainResponse:
        """Updates the properties of a domain, including creating or selecting a dead letter queue or an encryption key.
        After a domain is created, the name can’t be changed. Use this API or CreateDomain to enable identity
        resolution: set Matching to true. To prevent cross-service impersonation when you call this API, see
        Cross-service confused deputy prevention for sample policies that you should apply. To add or remove tags on an
        existing Domain, see TagResource/UntagResource.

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
            await self._with_raw_response.update_domain(domain_name, body=body, request_options=request_options)
        )

    async def update_domain_amazon_connect_service_domain_api(
        self, x_amz_target: XAmzTargetUpdateDomainOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the specified domain. This API has clobber behavior, and clears and replaces all attributes. If an
        optional field, such as 'Description' is not provided, it is removed from the domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_domain_amazon_connect_service_domain_api(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDomainApiWithRawResponse:
        return self._with_raw_response


class DomainApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_domain(
        self,
        *,
        body: DomainsRequest | DomainsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDomainResponse, CreateDomainErrorBody]:
        """Creates a domain, which is a container for all case data, such as cases, fields, templates and layouts. Each
        Connect Customer instance can be associated with only one Cases domain. This will not associate your connect
        instance to Cases domain. Instead, use the Connect Customer CreateIntegrationAssociation API. You need specific
        IAM permissions to successfully associate the Cases domain. For more information, see Onboard to Cases.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_case_rules_api("/domains"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsRequest | DomainsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDomainResponse],
            error_mapper=create_domain_error_mapper,
            request_options=request_options,
        )

    def create_domain_amazon_connect_service_domain_api(
        self,
        domain_name: str,
        *,
        body: DomainsRequestCreateDomain | DomainsRequestCreateDomainDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ProfileCreateDomainResponse, CreateDomainAmazonConnectServiceDomainApiErrorBody]:
        """Creates a domain, which is a container for all customer data, such as customer profile attributes, object
        types, profile keys, and encryption keys. You can create multiple domains, and each domain can have multiple
        third-party integrations. Each Connect Customer instance can be associated with only one domain. Multiple
        Connect Customer instances can be associated with one domain. Use this API or UpdateDomain to enable identity
        resolution: set Matching to true. To prevent cross-service impersonation when you call this API, see
        Cross-service confused deputy prevention for sample policies that you should apply. It is not possible to
        associate a Customer Profiles domain with an Amazon Connect Instance directly from the API. If you would like to
        create a domain and associate a Customer Profiles domain, use the Amazon Connect admin website. For more
        information, see Enable Customer Profiles. Each Amazon Connect instance can be associated with only one domain.
        Multiple Amazon Connect instances can be associated with one domain.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsRequestCreateDomain | DomainsRequestCreateDomainDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ProfileCreateDomainResponse],
            error_mapper=create_domain_amazon_connect_service_domain_api_error_mapper,
            request_options=request_options,
        )

    def create_domain_amazon_connect_service_domain_api_variant_athcqd(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateDomainAmazonConnectServiceDomainApiVariantAthcqdErrorBody]:
        """Creates a domain that contains all Amazon Connect Voice ID data, such as speakers, fraudsters, customer
        audio, and voiceprints. Every domain is created with a default watchlist that fraudsters can be a part of.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#CreateDomain"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_domain_amazon_connect_service_domain_api_variant_athcqd_error_mapper,
            request_options=request_options,
        )

    def delete_domain(
        self, domain_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDomainErrorBody]:
        """Deletes a Cases domain. After deleting your domain you must disassociate the deleted domain from your Connect
        Customer instance with another API call before being able to use Cases again with this Connect Customer
        instance. See DeleteIntegrationAssociation.

        Args:
            domain_id: The unique identifier of the Cases domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_case_rules_api("/domains/{domainId}"),
            path_params=[param[str]("domainId", domain_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_domain_error_mapper,
            request_options=request_options,
        )

    def delete_domain_amazon_connect_service_domain_api(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ProfileDeleteDomainResponse, DeleteDomainAmazonConnectServiceDomainApiErrorBody]:
        """Deletes a specific domain and all of its customer data, such as customer profile attributes and their related
        objects.

        Args:
            domain_name: The unique name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/domains/{DomainName}"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ProfileDeleteDomainResponse],
            error_mapper=delete_domain_amazon_connect_service_domain_api_error_mapper,
            request_options=request_options,
        )

    def delete_domain_amazon_connect_service_domain_api_post(
        self, x_amz_target: XAmzTargetDeleteDomainOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDomainAmazonConnectServiceDomainApiPostErrorBody]:
        """Deletes the specified domain from Voice ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DeleteDomain"),
            headers=[
                param[XAmzTargetDeleteDomainOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_domain_amazon_connect_service_domain_api_post_error_mapper,
            request_options=request_options,
        )

    def describe_domain(
        self, x_amz_target: XAmzTargetDescribeDomainOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeDomainErrorBody]:
        """Describes the specified domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DescribeDomain"),
            headers=[
                param[XAmzTargetDescribeDomainOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_domain_error_mapper,
            request_options=request_options,
        )

    def get_domain(
        self, domain_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDomainResponse, GetDomainErrorBody]:
        """Returns information about a specific domain if it exists.

        Args:
            domain_id: The unique identifier of the Cases domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_case_rules_api("/domains/{domainId}"),
            path_params=[param[str]("domainId", domain_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDomainResponse],
            error_mapper=get_domain_error_mapper,
            request_options=request_options,
        )

    def get_domain_amazon_connect_service_domain_api(
        self, domain_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ProfileGetDomainResponse, GetDomainAmazonConnectServiceDomainApiErrorBody]:
        """Returns information about a specific domain.

        Args:
            domain_name: The unique name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}"),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ProfileGetDomainResponse],
            error_mapper=get_domain_amazon_connect_service_domain_api_error_mapper,
            request_options=request_options,
        )

    def list_domains(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ProfileListDomainsResponse, ListDomainsErrorBody]:
        """Returns a list of all the domains for an AWS account that have been created.

        Args:
            next_token: The pagination token from the previous ListDomain API call.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains"),
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ProfileListDomainsResponse],
            error_mapper=list_domains_error_mapper,
            request_options=request_options,
        )

    def list_domains_amazon_connect_service_domain_api(
        self, x_amz_target: XAmzTargetListDomainsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDomainsAmazonConnectServiceDomainApiErrorBody]:
        """Lists all the domains in the Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#ListDomains"),
            headers=[
                param[XAmzTargetListDomainsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_domains_amazon_connect_service_domain_api_error_mapper,
            request_options=request_options,
        )

    def update_domain(
        self,
        domain_name: str,
        *,
        body: DomainsRequestUpdateDomain | DomainsRequestUpdateDomainDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDomainResponse, UpdateDomainErrorBody]:
        """Updates the properties of a domain, including creating or selecting a dead letter queue or an encryption key.
        After a domain is created, the name can’t be changed. Use this API or CreateDomain to enable identity
        resolution: set Matching to true. To prevent cross-service impersonation when you call this API, see
        Cross-service confused deputy prevention for sample policies that you should apply. To add or remove tags on an
        existing Domain, see TagResource/UntagResource.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsRequestUpdateDomain | DomainsRequestUpdateDomainDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateDomainResponse],
            error_mapper=update_domain_error_mapper,
            request_options=request_options,
        )

    def update_domain_amazon_connect_service_domain_api(
        self, x_amz_target: XAmzTargetUpdateDomainOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateDomainAmazonConnectServiceDomainApiErrorBody]:
        """Updates the specified domain. This API has clobber behavior, and clears and replaces all attributes. If an
        optional field, such as 'Description' is not provided, it is removed from the domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#UpdateDomain"),
            headers=[
                param[XAmzTargetUpdateDomainOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_domain_amazon_connect_service_domain_api_error_mapper,
            request_options=request_options,
        )


class AsyncDomainApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_domain(
        self,
        *,
        body: DomainsRequest | DomainsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDomainResponse, CreateDomainErrorBody]:
        """Creates a domain, which is a container for all case data, such as cases, fields, templates and layouts. Each
        Connect Customer instance can be associated with only one Cases domain. This will not associate your connect
        instance to Cases domain. Instead, use the Connect Customer CreateIntegrationAssociation API. You need specific
        IAM permissions to successfully associate the Cases domain. For more information, see Onboard to Cases.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_case_rules_api("/domains"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsRequest | DomainsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDomainResponse],
            error_mapper=create_domain_error_mapper,
            request_options=request_options,
        )

    async def create_domain_amazon_connect_service_domain_api(
        self,
        domain_name: str,
        *,
        body: DomainsRequestCreateDomain | DomainsRequestCreateDomainDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ProfileCreateDomainResponse, CreateDomainAmazonConnectServiceDomainApiErrorBody]:
        """Creates a domain, which is a container for all customer data, such as customer profile attributes, object
        types, profile keys, and encryption keys. You can create multiple domains, and each domain can have multiple
        third-party integrations. Each Connect Customer instance can be associated with only one domain. Multiple
        Connect Customer instances can be associated with one domain. Use this API or UpdateDomain to enable identity
        resolution: set Matching to true. To prevent cross-service impersonation when you call this API, see
        Cross-service confused deputy prevention for sample policies that you should apply. It is not possible to
        associate a Customer Profiles domain with an Amazon Connect Instance directly from the API. If you would like to
        create a domain and associate a Customer Profiles domain, use the Amazon Connect admin website. For more
        information, see Enable Customer Profiles. Each Amazon Connect instance can be associated with only one domain.
        Multiple Amazon Connect instances can be associated with one domain.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsRequestCreateDomain | DomainsRequestCreateDomainDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ProfileCreateDomainResponse],
            error_mapper=create_domain_amazon_connect_service_domain_api_error_mapper,
            request_options=request_options,
        )

    async def create_domain_amazon_connect_service_domain_api_variant_athcqd(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateDomainAmazonConnectServiceDomainApiVariantAthcqdErrorBody]:
        """Creates a domain that contains all Amazon Connect Voice ID data, such as speakers, fraudsters, customer
        audio, and voiceprints. Every domain is created with a default watchlist that fraudsters can be a part of.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#CreateDomain"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_domain_amazon_connect_service_domain_api_variant_athcqd_error_mapper,
            request_options=request_options,
        )

    async def delete_domain(
        self, domain_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDomainErrorBody]:
        """Deletes a Cases domain. After deleting your domain you must disassociate the deleted domain from your Connect
        Customer instance with another API call before being able to use Cases again with this Connect Customer
        instance. See DeleteIntegrationAssociation.

        Args:
            domain_id: The unique identifier of the Cases domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_connect_service_case_rules_api("/domains/{domainId}"),
            path_params=[param[str]("domainId", domain_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_domain_error_mapper,
            request_options=request_options,
        )

    async def delete_domain_amazon_connect_service_domain_api(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ProfileDeleteDomainResponse, DeleteDomainAmazonConnectServiceDomainApiErrorBody]:
        """Deletes a specific domain and all of its customer data, such as customer profile attributes and their related
        objects.

        Args:
            domain_name: The unique name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/domains/{DomainName}"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ProfileDeleteDomainResponse],
            error_mapper=delete_domain_amazon_connect_service_domain_api_error_mapper,
            request_options=request_options,
        )

    async def delete_domain_amazon_connect_service_domain_api_post(
        self, x_amz_target: XAmzTargetDeleteDomainOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDomainAmazonConnectServiceDomainApiPostErrorBody]:
        """Deletes the specified domain from Voice ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DeleteDomain"),
            headers=[
                param[XAmzTargetDeleteDomainOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_domain_amazon_connect_service_domain_api_post_error_mapper,
            request_options=request_options,
        )

    async def describe_domain(
        self, x_amz_target: XAmzTargetDescribeDomainOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeDomainErrorBody]:
        """Describes the specified domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#DescribeDomain"),
            headers=[
                param[XAmzTargetDescribeDomainOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_domain_error_mapper,
            request_options=request_options,
        )

    async def get_domain(
        self, domain_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDomainResponse, GetDomainErrorBody]:
        """Returns information about a specific domain if it exists.

        Args:
            domain_id: The unique identifier of the Cases domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_case_rules_api("/domains/{domainId}"),
            path_params=[param[str]("domainId", domain_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDomainResponse],
            error_mapper=get_domain_error_mapper,
            request_options=request_options,
        )

    async def get_domain_amazon_connect_service_domain_api(
        self, domain_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ProfileGetDomainResponse, GetDomainAmazonConnectServiceDomainApiErrorBody]:
        """Returns information about a specific domain.

        Args:
            domain_name: The unique name of the domain.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}"),
            path_params=[param[str]("DomainName", domain_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ProfileGetDomainResponse],
            error_mapper=get_domain_amazon_connect_service_domain_api_error_mapper,
            request_options=request_options,
        )

    async def list_domains(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ProfileListDomainsResponse, ListDomainsErrorBody]:
        """Returns a list of all the domains for an AWS account that have been created.

        Args:
            next_token: The pagination token from the previous ListDomain API call.
            max_results: The maximum number of objects returned per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains"),
            query_params=[param[str | None]("next-token", next_token), param[int | None]("max-results", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ProfileListDomainsResponse],
            error_mapper=list_domains_error_mapper,
            request_options=request_options,
        )

    async def list_domains_amazon_connect_service_domain_api(
        self, x_amz_target: XAmzTargetListDomainsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDomainsAmazonConnectServiceDomainApiErrorBody]:
        """Lists all the domains in the Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#ListDomains"),
            headers=[
                param[XAmzTargetListDomainsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_domains_amazon_connect_service_domain_api_error_mapper,
            request_options=request_options,
        )

    async def update_domain(
        self,
        domain_name: str,
        *,
        body: DomainsRequestUpdateDomain | DomainsRequestUpdateDomainDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateDomainResponse, UpdateDomainErrorBody]:
        """Updates the properties of a domain, including creating or selecting a dead letter queue or an encryption key.
        After a domain is created, the name can’t be changed. Use this API or CreateDomain to enable identity
        resolution: set Matching to true. To prevent cross-service impersonation when you call this API, see
        Cross-service confused deputy prevention for sample policies that you should apply. To add or remove tags on an
        existing Domain, see TagResource/UntagResource.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsRequestUpdateDomain | DomainsRequestUpdateDomainDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateDomainResponse],
            error_mapper=update_domain_error_mapper,
            request_options=request_options,
        )

    async def update_domain_amazon_connect_service_domain_api(
        self, x_amz_target: XAmzTargetUpdateDomainOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateDomainAmazonConnectServiceDomainApiErrorBody]:
        """Updates the specified domain. This API has clobber behavior, and clears and replaces all attributes. If an
        optional field, such as 'Description' is not provided, it is removed from the domain.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/#UpdateDomain"),
            headers=[
                param[XAmzTargetUpdateDomainOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_domain_amazon_connect_service_domain_api_error_mapper,
            request_options=request_options,
        )
