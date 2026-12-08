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
from ..errors.create_integration_association_error import (
    CreateIntegrationAssociationErrorBody,
    create_integration_association_error_mapper,
)
from ..errors.delete_integration_association_error import (
    DeleteIntegrationAssociationErrorBody,
    delete_integration_association_error_mapper,
)
from ..errors.list_integration_associations_error import (
    ListIntegrationAssociationsErrorBody,
    list_integration_associations_error_mapper,
)
from ..models.create_integration_association_response import CreateIntegrationAssociationResponse
from ..models.enums.integration_type_list_integration_associations import (
    IntegrationTypeListIntegrationAssociationsOrStr,
)
from ..models.instance_integration_associations_request import (
    InstanceIntegrationAssociationsRequest,
    InstanceIntegrationAssociationsRequestDict,
)
from ..models.list_integration_associations_response import ListIntegrationAssociationsResponse
from ..server.server import Server


class IntegrationAssociations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IntegrationAssociationsWithRawResponse(client, server, auth)

    def create_integration_association(
        self,
        instance_id: str,
        *,
        body: InstanceIntegrationAssociationsRequest | InstanceIntegrationAssociationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateIntegrationAssociationResponse:
        """Creates an Amazon Web Services resource association with an Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidRequestException |
                ResourceNotFoundException | DuplicateResourceException | ThrottlingException | InternalServiceException
                | RawError``."""
        return unwrap(
            self._with_raw_response.create_integration_association(
                instance_id, body=body, request_options=request_options
            ),
        )

    def delete_integration_association(
        self, instance_id: str, integration_association_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes an Amazon Web Services resource association from an Connect Customer instance. The association must
        not have any use cases associated with it.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            integration_association_id: The identifier for the integration association.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_integration_association(
                instance_id, integration_association_id, request_options=request_options
            ),
        )

    def list_integration_associations(
        self,
        instance_id: str,
        *,
        integration_type: IntegrationTypeListIntegrationAssociationsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        integration_arn: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListIntegrationAssociationsResponse:
        """Provides summary information about the Amazon Web Services resource associations for the specified Connect
        Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            integration_type: The integration type.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            integration_arn: The Amazon Resource Name (ARN) of the integration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_integration_associations(
                instance_id,
                integration_type=integration_type,
                next_token=next_token,
                max_results=max_results,
                integration_arn=integration_arn,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> IntegrationAssociationsWithRawResponse:
        return self._with_raw_response


class AsyncIntegrationAssociations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIntegrationAssociationsWithRawResponse(client, server, auth)

    async def create_integration_association(
        self,
        instance_id: str,
        *,
        body: InstanceIntegrationAssociationsRequest | InstanceIntegrationAssociationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateIntegrationAssociationResponse:
        """Creates an Amazon Web Services resource association with an Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidRequestException |
                ResourceNotFoundException | DuplicateResourceException | ThrottlingException | InternalServiceException
                | RawError``."""
        return unwrap(
            await self._with_raw_response.create_integration_association(
                instance_id, body=body, request_options=request_options
            ),
        )

    async def delete_integration_association(
        self,
        instance_id: str,
        integration_association_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Deletes an Amazon Web Services resource association from an Connect Customer instance. The association must
        not have any use cases associated with it.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            integration_association_id: The identifier for the integration association.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_integration_association(
                instance_id, integration_association_id, request_options=request_options
            ),
        )

    async def list_integration_associations(
        self,
        instance_id: str,
        *,
        integration_type: IntegrationTypeListIntegrationAssociationsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        integration_arn: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListIntegrationAssociationsResponse:
        """Provides summary information about the Amazon Web Services resource associations for the specified Connect
        Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            integration_type: The integration type.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            integration_arn: The Amazon Resource Name (ARN) of the integration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidRequestException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidRequestException | ResourceNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_integration_associations(
                instance_id,
                integration_type=integration_type,
                next_token=next_token,
                max_results=max_results,
                integration_arn=integration_arn,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncIntegrationAssociationsWithRawResponse:
        return self._with_raw_response


class IntegrationAssociationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_integration_association(
        self,
        instance_id: str,
        *,
        body: InstanceIntegrationAssociationsRequest | InstanceIntegrationAssociationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIntegrationAssociationResponse, CreateIntegrationAssociationErrorBody]:
        """Creates an Amazon Web Services resource association with an Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/instance/{InstanceId}/integration-associations"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InstanceIntegrationAssociationsRequest | InstanceIntegrationAssociationsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateIntegrationAssociationResponse],
            error_mapper=create_integration_association_error_mapper,
            request_options=request_options,
        )

    def delete_integration_association(
        self, instance_id: str, integration_association_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteIntegrationAssociationErrorBody]:
        """Deletes an Amazon Web Services resource association from an Connect Customer instance. The association must
        not have any use cases associated with it.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            integration_association_id: The identifier for the integration association.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/instance/{InstanceId}/integration-associations/{IntegrationAssociationId}"
            ),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("IntegrationAssociationId", integration_association_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_integration_association_error_mapper,
            request_options=request_options,
        )

    def list_integration_associations(
        self,
        instance_id: str,
        *,
        integration_type: IntegrationTypeListIntegrationAssociationsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        integration_arn: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIntegrationAssociationsResponse, ListIntegrationAssociationsErrorBody]:
        """Provides summary information about the Amazon Web Services resource associations for the specified Connect
        Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            integration_type: The integration type.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            integration_arn: The Amazon Resource Name (ARN) of the integration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/instance/{InstanceId}/integration-associations"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[
                param[IntegrationTypeListIntegrationAssociationsOrStr | None]("integrationType", integration_type),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("integrationArn", integration_arn),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListIntegrationAssociationsResponse],
            error_mapper=list_integration_associations_error_mapper,
            request_options=request_options,
        )


class AsyncIntegrationAssociationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_integration_association(
        self,
        instance_id: str,
        *,
        body: InstanceIntegrationAssociationsRequest | InstanceIntegrationAssociationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateIntegrationAssociationResponse, CreateIntegrationAssociationErrorBody]:
        """Creates an Amazon Web Services resource association with an Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/instance/{InstanceId}/integration-associations"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[InstanceIntegrationAssociationsRequest | InstanceIntegrationAssociationsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateIntegrationAssociationResponse],
            error_mapper=create_integration_association_error_mapper,
            request_options=request_options,
        )

    async def delete_integration_association(
        self,
        instance_id: str,
        integration_association_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DeleteIntegrationAssociationErrorBody]:
        """Deletes an Amazon Web Services resource association from an Connect Customer instance. The association must
        not have any use cases associated with it.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            integration_association_id: The identifier for the integration association.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default(
                "/instance/{InstanceId}/integration-associations/{IntegrationAssociationId}"
            ),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("IntegrationAssociationId", integration_association_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_integration_association_error_mapper,
            request_options=request_options,
        )

    async def list_integration_associations(
        self,
        instance_id: str,
        *,
        integration_type: IntegrationTypeListIntegrationAssociationsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        integration_arn: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIntegrationAssociationsResponse, ListIntegrationAssociationsErrorBody]:
        """Provides summary information about the Amazon Web Services resource associations for the specified Connect
        Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            integration_type: The integration type.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            integration_arn: The Amazon Resource Name (ARN) of the integration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/instance/{InstanceId}/integration-associations"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[
                param[IntegrationTypeListIntegrationAssociationsOrStr | None]("integrationType", integration_type),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("integrationArn", integration_arn),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListIntegrationAssociationsResponse],
            error_mapper=list_integration_associations_error_mapper,
            request_options=request_options,
        )
