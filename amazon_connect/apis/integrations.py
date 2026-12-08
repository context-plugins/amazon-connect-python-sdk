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
from ..errors.delete_connect_instance_integration_error import (
    DeleteConnectInstanceIntegrationErrorBody,
    delete_connect_instance_integration_error_mapper,
)
from ..errors.delete_integration_error import DeleteIntegrationErrorBody, delete_integration_error_mapper
from ..errors.get_integration_error import GetIntegrationErrorBody, get_integration_error_mapper
from ..errors.list_account_integrations_error import (
    ListAccountIntegrationsErrorBody,
    list_account_integrations_error_mapper,
)
from ..errors.list_connect_instance_integrations_error import (
    ListConnectInstanceIntegrationsErrorBody,
    list_connect_instance_integrations_error_mapper,
)
from ..errors.list_integrations_error import ListIntegrationsErrorBody, list_integrations_error_mapper
from ..errors.put_connect_instance_integration_error import (
    PutConnectInstanceIntegrationErrorBody,
    put_connect_instance_integration_error_mapper,
)
from ..errors.put_integration_error import PutIntegrationErrorBody, put_integration_error_mapper
from ..models.delete_integration_response import DeleteIntegrationResponse
from ..models.domains_integrations_delete_request import (
    DomainsIntegrationsDeleteRequest,
    DomainsIntegrationsDeleteRequestDict,
)
from ..models.domains_integrations_request import DomainsIntegrationsRequest, DomainsIntegrationsRequestDict
from ..models.domains_integrations_request_put_integration import (
    DomainsIntegrationsRequestPutIntegration,
    DomainsIntegrationsRequestPutIntegrationDict,
)
from ..models.get_integration_response import GetIntegrationResponse
from ..models.integrations_request import IntegrationsRequest, IntegrationsRequestDict
from ..models.list_account_integrations_response import ListAccountIntegrationsResponse
from ..models.list_connect_instance_integrations_response import ListConnectInstanceIntegrationsResponse
from ..models.list_integrations_response import ListIntegrationsResponse
from ..models.put_integration_response import PutIntegrationResponse
from ..models.v2_connect_instance_integrations_delete_request import (
    V2ConnectInstanceIntegrationsDeleteRequest,
    V2ConnectInstanceIntegrationsDeleteRequestDict,
)
from ..models.v2_connect_instance_integrations_request import (
    V2ConnectInstanceIntegrationsRequest,
    V2ConnectInstanceIntegrationsRequestDict,
)
from ..server.server import Server


class Integrations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IntegrationsWithRawResponse(client, server, auth)

    def delete_connect_instance_integration(
        self,
        connect_instance_id: str,
        *,
        body: V2ConnectInstanceIntegrationsDeleteRequest | V2ConnectInstanceIntegrationsDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Delete the integration for the specified Amazon Connect instance.

        Args:
            connect_instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsThrottlingException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_connect_instance_integration(
                connect_instance_id, body=body, request_options=request_options
            ),
        )

    def delete_integration(
        self,
        domain_name: str,
        *,
        body: DomainsIntegrationsDeleteRequest | DomainsIntegrationsDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteIntegrationResponse:
        """Removes an integration from a specific domain.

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
            self._with_raw_response.delete_integration(domain_name, body=body, request_options=request_options)
        )

    def get_integration(
        self,
        domain_name: str,
        *,
        body: DomainsIntegrationsRequest | DomainsIntegrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetIntegrationResponse:
        """Returns an integration for a domain.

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
        return unwrap(self._with_raw_response.get_integration(domain_name, body=body, request_options=request_options))

    def list_account_integrations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        include_hidden: bool | None = None,
        body: IntegrationsRequest | IntegrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAccountIntegrationsResponse:
        """Lists all of the integrations associated to a specific URI in the AWS account.

        Args:
            next_token: The pagination token from the previous ListAccountIntegrations API call.
            max_results: The maximum number of objects returned per page.
            include_hidden: Boolean to indicate if hidden integration should be returned. Defaults to False.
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
            self._with_raw_response.list_account_integrations(
                next_token=next_token,
                max_results=max_results,
                include_hidden=include_hidden,
                body=body,
                request_options=request_options,
            ),
        )

    def list_connect_instance_integrations(
        self,
        connect_instance_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListConnectInstanceIntegrationsResponse:
        """Provides summary information about the integration under the specified Connect instance.

        Args:
            connect_instance_id: Value sent with the request.
            max_results: Value sent with the request.
            next_token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsThrottlingException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_connect_instance_integrations(
                connect_instance_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_integrations(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        include_hidden: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListIntegrationsResponse:
        """Lists all of the integrations in your domain.

        Args:
            domain_name: The unique name of the domain.
            next_token: The pagination token from the previous ListIntegrations API call.
            max_results: The maximum number of objects returned per page.
            include_hidden: Boolean to indicate if hidden integration should be returned. Defaults to False.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_integrations(
                domain_name,
                next_token=next_token,
                max_results=max_results,
                include_hidden=include_hidden,
                request_options=request_options,
            ),
        )

    def put_connect_instance_integration(
        self,
        connect_instance_id: str,
        *,
        body: V2ConnectInstanceIntegrationsRequest | V2ConnectInstanceIntegrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Put or update the integration for the specified Amazon Connect instance.

        Args:
            connect_instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsConflictException | ConnectCampaignsThrottlingException |
                ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.put_connect_instance_integration(
                connect_instance_id, body=body, request_options=request_options
            ),
        )

    def put_integration(
        self,
        domain_name: str,
        *,
        body: DomainsIntegrationsRequestPutIntegration | DomainsIntegrationsRequestPutIntegrationDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutIntegrationResponse:
        """Adds an integration between the service and a third-party service, which includes Amazon AppFlow and Amazon
        Connect. An integration can belong to only one domain. To add or remove tags on an existing Integration, see
        TagResource / UntagResource.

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
        return unwrap(self._with_raw_response.put_integration(domain_name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> IntegrationsWithRawResponse:
        return self._with_raw_response


class AsyncIntegrations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIntegrationsWithRawResponse(client, server, auth)

    async def delete_connect_instance_integration(
        self,
        connect_instance_id: str,
        *,
        body: V2ConnectInstanceIntegrationsDeleteRequest | V2ConnectInstanceIntegrationsDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Delete the integration for the specified Amazon Connect instance.

        Args:
            connect_instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsThrottlingException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_connect_instance_integration(
                connect_instance_id, body=body, request_options=request_options
            ),
        )

    async def delete_integration(
        self,
        domain_name: str,
        *,
        body: DomainsIntegrationsDeleteRequest | DomainsIntegrationsDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteIntegrationResponse:
        """Removes an integration from a specific domain.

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
            await self._with_raw_response.delete_integration(domain_name, body=body, request_options=request_options)
        )

    async def get_integration(
        self,
        domain_name: str,
        *,
        body: DomainsIntegrationsRequest | DomainsIntegrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetIntegrationResponse:
        """Returns an integration for a domain.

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
            await self._with_raw_response.get_integration(domain_name, body=body, request_options=request_options)
        )

    async def list_account_integrations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        include_hidden: bool | None = None,
        body: IntegrationsRequest | IntegrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAccountIntegrationsResponse:
        """Lists all of the integrations associated to a specific URI in the AWS account.

        Args:
            next_token: The pagination token from the previous ListAccountIntegrations API call.
            max_results: The maximum number of objects returned per page.
            include_hidden: Boolean to indicate if hidden integration should be returned. Defaults to False.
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
            await self._with_raw_response.list_account_integrations(
                next_token=next_token,
                max_results=max_results,
                include_hidden=include_hidden,
                body=body,
                request_options=request_options,
            ),
        )

    async def list_connect_instance_integrations(
        self,
        connect_instance_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListConnectInstanceIntegrationsResponse:
        """Provides summary information about the integration under the specified Connect instance.

        Args:
            connect_instance_id: Value sent with the request.
            max_results: Value sent with the request.
            next_token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsThrottlingException | ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_connect_instance_integrations(
                connect_instance_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_integrations(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        include_hidden: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListIntegrationsResponse:
        """Lists all of the integrations in your domain.

        Args:
            domain_name: The unique name of the domain.
            next_token: The pagination token from the previous ListIntegrations API call.
            max_results: The maximum number of objects returned per page.
            include_hidden: Boolean to indicate if hidden integration should be returned. Defaults to False.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException InternalServerException ResourceNotFoundException
                ThrottlingException ``error`` is ``BadRequestException | AccessDeniedException |
                ProfileResourceNotFoundException | ThrottlingException | ProfileInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_integrations(
                domain_name,
                next_token=next_token,
                max_results=max_results,
                include_hidden=include_hidden,
                request_options=request_options,
            ),
        )

    async def put_connect_instance_integration(
        self,
        connect_instance_id: str,
        *,
        body: V2ConnectInstanceIntegrationsRequest | V2ConnectInstanceIntegrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Put or update the integration for the specified Amazon Connect instance.

        Args:
            connect_instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ConnectCampaignsValidationException |
                ConnectCampaignsAccessDeniedException | ConnectCampaignsResourceNotFoundException |
                ConnectCampaignsConflictException | ConnectCampaignsThrottlingException |
                ConnectCampaignsInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.put_connect_instance_integration(
                connect_instance_id, body=body, request_options=request_options
            ),
        )

    async def put_integration(
        self,
        domain_name: str,
        *,
        body: DomainsIntegrationsRequestPutIntegration | DomainsIntegrationsRequestPutIntegrationDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutIntegrationResponse:
        """Adds an integration between the service and a third-party service, which includes Amazon AppFlow and Amazon
        Connect. An integration can belong to only one domain. To add or remove tags on an existing Integration, see
        TagResource / UntagResource.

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
            await self._with_raw_response.put_integration(domain_name, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncIntegrationsWithRawResponse:
        return self._with_raw_response


class IntegrationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_connect_instance_integration(
        self,
        connect_instance_id: str,
        *,
        body: V2ConnectInstanceIntegrationsDeleteRequest | V2ConnectInstanceIntegrationsDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteConnectInstanceIntegrationErrorBody]:
        """Delete the integration for the specified Amazon Connect instance.

        Args:
            connect_instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/v2/connect-instance/{connectInstanceId}/integrations/delete"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2ConnectInstanceIntegrationsDeleteRequest | V2ConnectInstanceIntegrationsDeleteRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_connect_instance_integration_error_mapper,
            request_options=request_options,
        )

    def delete_integration(
        self,
        domain_name: str,
        *,
        body: DomainsIntegrationsDeleteRequest | DomainsIntegrationsDeleteRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteIntegrationResponse, DeleteIntegrationErrorBody]:
        """Removes an integration from a specific domain.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/integrations/delete"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsIntegrationsDeleteRequest | DomainsIntegrationsDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteIntegrationResponse],
            error_mapper=delete_integration_error_mapper,
            request_options=request_options,
        )

    def get_integration(
        self,
        domain_name: str,
        *,
        body: DomainsIntegrationsRequest | DomainsIntegrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetIntegrationResponse, GetIntegrationErrorBody]:
        """Returns an integration for a domain.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/integrations"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsIntegrationsRequest | DomainsIntegrationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIntegrationResponse],
            error_mapper=get_integration_error_mapper,
            request_options=request_options,
        )

    def list_account_integrations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        include_hidden: bool | None = None,
        body: IntegrationsRequest | IntegrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAccountIntegrationsResponse, ListAccountIntegrationsErrorBody]:
        """Lists all of the integrations associated to a specific URI in the AWS account.

        Args:
            next_token: The pagination token from the previous ListAccountIntegrations API call.
            max_results: The maximum number of objects returned per page.
            include_hidden: Boolean to indicate if hidden integration should be returned. Defaults to False.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/integrations"),
            query_params=[
                param[str | None]("next-token", next_token),
                param[int | None]("max-results", max_results),
                param[bool | None]("include-hidden", include_hidden),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IntegrationsRequest | IntegrationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAccountIntegrationsResponse],
            error_mapper=list_account_integrations_error_mapper,
            request_options=request_options,
        )

    def list_connect_instance_integrations(
        self,
        connect_instance_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConnectInstanceIntegrationsResponse, ListConnectInstanceIntegrationsErrorBody]:
        """Provides summary information about the integration under the specified Connect instance.

        Args:
            connect_instance_id: Value sent with the request.
            max_results: Value sent with the request.
            next_token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/v2/connect-instance/{connectInstanceId}/integrations"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListConnectInstanceIntegrationsResponse],
            error_mapper=list_connect_instance_integrations_error_mapper,
            request_options=request_options,
        )

    def list_integrations(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        include_hidden: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIntegrationsResponse, ListIntegrationsErrorBody]:
        """Lists all of the integrations in your domain.

        Args:
            domain_name: The unique name of the domain.
            next_token: The pagination token from the previous ListIntegrations API call.
            max_results: The maximum number of objects returned per page.
            include_hidden: Boolean to indicate if hidden integration should be returned. Defaults to False.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/integrations"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[
                param[str | None]("next-token", next_token),
                param[int | None]("max-results", max_results),
                param[bool | None]("include-hidden", include_hidden),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListIntegrationsResponse],
            error_mapper=list_integrations_error_mapper,
            request_options=request_options,
        )

    def put_connect_instance_integration(
        self,
        connect_instance_id: str,
        *,
        body: V2ConnectInstanceIntegrationsRequest | V2ConnectInstanceIntegrationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, PutConnectInstanceIntegrationErrorBody]:
        """Put or update the integration for the specified Amazon Connect instance.

        Args:
            connect_instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/v2/connect-instance/{connectInstanceId}/integrations"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ConnectInstanceIntegrationsRequest | V2ConnectInstanceIntegrationsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=put_connect_instance_integration_error_mapper,
            request_options=request_options,
        )

    def put_integration(
        self,
        domain_name: str,
        *,
        body: DomainsIntegrationsRequestPutIntegration | DomainsIntegrationsRequestPutIntegrationDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutIntegrationResponse, PutIntegrationErrorBody]:
        """Adds an integration between the service and a third-party service, which includes Amazon AppFlow and Amazon
        Connect. An integration can belong to only one domain. To add or remove tags on an existing Integration, see
        TagResource / UntagResource.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}/integrations"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DomainsIntegrationsRequestPutIntegration | DomainsIntegrationsRequestPutIntegrationDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutIntegrationResponse],
            error_mapper=put_integration_error_mapper,
            request_options=request_options,
        )


class AsyncIntegrationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_connect_instance_integration(
        self,
        connect_instance_id: str,
        *,
        body: V2ConnectInstanceIntegrationsDeleteRequest | V2ConnectInstanceIntegrationsDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteConnectInstanceIntegrationErrorBody]:
        """Delete the integration for the specified Amazon Connect instance.

        Args:
            connect_instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/v2/connect-instance/{connectInstanceId}/integrations/delete"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                V2ConnectInstanceIntegrationsDeleteRequest | V2ConnectInstanceIntegrationsDeleteRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_connect_instance_integration_error_mapper,
            request_options=request_options,
        )

    async def delete_integration(
        self,
        domain_name: str,
        *,
        body: DomainsIntegrationsDeleteRequest | DomainsIntegrationsDeleteRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteIntegrationResponse, DeleteIntegrationErrorBody]:
        """Removes an integration from a specific domain.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/integrations/delete"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsIntegrationsDeleteRequest | DomainsIntegrationsDeleteRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteIntegrationResponse],
            error_mapper=delete_integration_error_mapper,
            request_options=request_options,
        )

    async def get_integration(
        self,
        domain_name: str,
        *,
        body: DomainsIntegrationsRequest | DomainsIntegrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetIntegrationResponse, GetIntegrationErrorBody]:
        """Returns an integration for a domain.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/domains/{DomainName}/integrations"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DomainsIntegrationsRequest | DomainsIntegrationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIntegrationResponse],
            error_mapper=get_integration_error_mapper,
            request_options=request_options,
        )

    async def list_account_integrations(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        include_hidden: bool | None = None,
        body: IntegrationsRequest | IntegrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAccountIntegrationsResponse, ListAccountIntegrationsErrorBody]:
        """Lists all of the integrations associated to a specific URI in the AWS account.

        Args:
            next_token: The pagination token from the previous ListAccountIntegrations API call.
            max_results: The maximum number of objects returned per page.
            include_hidden: Boolean to indicate if hidden integration should be returned. Defaults to False.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/integrations"),
            query_params=[
                param[str | None]("next-token", next_token),
                param[int | None]("max-results", max_results),
                param[bool | None]("include-hidden", include_hidden),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IntegrationsRequest | IntegrationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAccountIntegrationsResponse],
            error_mapper=list_account_integrations_error_mapper,
            request_options=request_options,
        )

    async def list_connect_instance_integrations(
        self,
        connect_instance_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConnectInstanceIntegrationsResponse, ListConnectInstanceIntegrationsErrorBody]:
        """Provides summary information about the integration under the specified Connect instance.

        Args:
            connect_instance_id: Value sent with the request.
            max_results: Value sent with the request.
            next_token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/v2/connect-instance/{connectInstanceId}/integrations"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListConnectInstanceIntegrationsResponse],
            error_mapper=list_connect_instance_integrations_error_mapper,
            request_options=request_options,
        )

    async def list_integrations(
        self,
        domain_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        include_hidden: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIntegrationsResponse, ListIntegrationsErrorBody]:
        """Lists all of the integrations in your domain.

        Args:
            domain_name: The unique name of the domain.
            next_token: The pagination token from the previous ListIntegrations API call.
            max_results: The maximum number of objects returned per page.
            include_hidden: Boolean to indicate if hidden integration should be returned. Defaults to False.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/domains/{DomainName}/integrations"),
            path_params=[param[str]("DomainName", domain_name)],
            query_params=[
                param[str | None]("next-token", next_token),
                param[int | None]("max-results", max_results),
                param[bool | None]("include-hidden", include_hidden),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListIntegrationsResponse],
            error_mapper=list_integrations_error_mapper,
            request_options=request_options,
        )

    async def put_connect_instance_integration(
        self,
        connect_instance_id: str,
        *,
        body: V2ConnectInstanceIntegrationsRequest | V2ConnectInstanceIntegrationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, PutConnectInstanceIntegrationErrorBody]:
        """Put or update the integration for the specified Amazon Connect instance.

        Args:
            connect_instance_id: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_amazon_connect_service_campaigns_api(
                "/v2/connect-instance/{connectInstanceId}/integrations"
            ),
            path_params=[param[str]("connectInstanceId", connect_instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V2ConnectInstanceIntegrationsRequest | V2ConnectInstanceIntegrationsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=put_connect_instance_integration_error_mapper,
            request_options=request_options,
        )

    async def put_integration(
        self,
        domain_name: str,
        *,
        body: DomainsIntegrationsRequestPutIntegration | DomainsIntegrationsRequestPutIntegrationDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutIntegrationResponse, PutIntegrationErrorBody]:
        """Adds an integration between the service and a third-party service, which includes Amazon AppFlow and Amazon
        Connect. An integration can belong to only one domain. To add or remove tags on an existing Integration, see
        TagResource / UntagResource.

        Args:
            domain_name: The unique name of the domain.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.secondary("/domains/{DomainName}/integrations"),
            path_params=[param[str]("DomainName", domain_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                DomainsIntegrationsRequestPutIntegration | DomainsIntegrationsRequestPutIntegrationDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutIntegrationResponse],
            error_mapper=put_integration_error_mapper,
            request_options=request_options,
        )
