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
from ..errors.update_contact_flow_metadata_error import (
    UpdateContactFlowMetadataErrorBody,
    update_contact_flow_metadata_error_mapper,
)
from ..errors.update_contact_flow_module_metadata_error import (
    UpdateContactFlowModuleMetadataErrorBody,
    update_contact_flow_module_metadata_error_mapper,
)
from ..errors.update_metric_metadata_error import UpdateMetricMetadataErrorBody, update_metric_metadata_error_mapper
from ..errors.update_phone_number_metadata_error import (
    UpdatePhoneNumberMetadataErrorBody,
    update_phone_number_metadata_error_mapper,
)
from ..errors.update_view_metadata_error import UpdateViewMetadataErrorBody, update_view_metadata_error_mapper
from ..errors.update_workspace_metadata_error import (
    UpdateWorkspaceMetadataErrorBody,
    update_workspace_metadata_error_mapper,
)
from ..models.contact_flow_modules_metadata_request import (
    ContactFlowModulesMetadataRequest,
    ContactFlowModulesMetadataRequestDict,
)
from ..models.contact_flows_metadata_request import ContactFlowsMetadataRequest, ContactFlowsMetadataRequestDict
from ..models.metrics_definitions_metadata_request import (
    MetricsDefinitionsMetadataRequest,
    MetricsDefinitionsMetadataRequestDict,
)
from ..models.phone_number_metadata_request import PhoneNumberMetadataRequest, PhoneNumberMetadataRequestDict
from ..models.views_metadata_request import ViewsMetadataRequest, ViewsMetadataRequestDict
from ..models.workspaces_metadata_request import WorkspacesMetadataRequest, WorkspacesMetadataRequestDict
from ..server.server import Server


class Metadata:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MetadataWithRawResponse(client, server, auth)

    def update_contact_flow_metadata(
        self,
        instance_id: str,
        contact_flow_id: str,
        *,
        body: ContactFlowsMetadataRequest | ContactFlowsMetadataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates metadata about specified flow.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DuplicateResourceException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_contact_flow_metadata(
                instance_id, contact_flow_id, body=body, request_options=request_options
            ),
        )

    def update_contact_flow_module_metadata(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        *,
        body: ContactFlowModulesMetadataRequest | ContactFlowModulesMetadataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates metadata about specified flow module.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException |
                DuplicateResourceException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_contact_flow_module_metadata(
                instance_id, contact_flow_module_id, body=body, request_options=request_options
            ),
        )

    def update_metric_metadata(
        self,
        instance_id: str,
        metric_id: str,
        *,
        body: MetricsDefinitionsMetadataRequest | MetricsDefinitionsMetadataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the name and/or description of an existing metric in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            metric_id: The identifier of the metric to update. Adding the $SAVED qualifier will update the saved version
                of the metric. Adding $LATEST or omitting a qualifier will update the published version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException |
                DuplicateResourceException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_metric_metadata(
                instance_id, metric_id, body=body, request_options=request_options
            ),
        )

    def update_phone_number_metadata(
        self,
        phone_number_id: str,
        *,
        body: PhoneNumberMetadataRequest | PhoneNumberMetadataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Updates a phone number’s metadata. To verify the status of a previous UpdatePhoneNumberMetadata operation,
        call the DescribePhoneNumber API.

        Args:
            phone_number_id: The Amazon Resource Name (ARN) or resource ID of the phone number.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException IdempotencyException; ResourceInUseException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException |
                IdempotencyException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_phone_number_metadata(
                phone_number_id, body=body, request_options=request_options
            ),
        )

    def update_view_metadata(
        self,
        instance_id: str,
        view_id: str,
        *,
        body: ViewsMetadataRequest | ViewsMetadataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the view metadata. Note that either Name or Description must be provided.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The identifier of the view. Both ViewArn and ViewId can be used.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException; ResourceInUseException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException |
                DuplicateResourceException | TooManyRequestsException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_view_metadata(
                instance_id, view_id, body=body, request_options=request_options
            ),
        )

    def update_workspace_metadata(
        self,
        instance_id: str,
        workspace_id: str,
        *,
        body: WorkspacesMetadataRequest | WorkspacesMetadataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the metadata of a workspace, such as its name and description.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException |
                DuplicateResourceException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_workspace_metadata(
                instance_id, workspace_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> MetadataWithRawResponse:
        return self._with_raw_response


class AsyncMetadata:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMetadataWithRawResponse(client, server, auth)

    async def update_contact_flow_metadata(
        self,
        instance_id: str,
        contact_flow_id: str,
        *,
        body: ContactFlowsMetadataRequest | ContactFlowsMetadataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates metadata about specified flow.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DuplicateResourceException InternalServiceException InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | ResourceNotFoundException | DuplicateResourceException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_contact_flow_metadata(
                instance_id, contact_flow_id, body=body, request_options=request_options
            ),
        )

    async def update_contact_flow_module_metadata(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        *,
        body: ContactFlowModulesMetadataRequest | ContactFlowModulesMetadataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates metadata about specified flow module.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException |
                DuplicateResourceException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_contact_flow_module_metadata(
                instance_id, contact_flow_module_id, body=body, request_options=request_options
            ),
        )

    async def update_metric_metadata(
        self,
        instance_id: str,
        metric_id: str,
        *,
        body: MetricsDefinitionsMetadataRequest | MetricsDefinitionsMetadataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the name and/or description of an existing metric in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            metric_id: The identifier of the metric to update. Adding the $SAVED qualifier will update the saved version
                of the metric. Adding $LATEST or omitting a qualifier will update the published version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException |
                DuplicateResourceException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_metric_metadata(
                instance_id, metric_id, body=body, request_options=request_options
            ),
        )

    async def update_phone_number_metadata(
        self,
        phone_number_id: str,
        *,
        body: PhoneNumberMetadataRequest | PhoneNumberMetadataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Updates a phone number’s metadata. To verify the status of a previous UpdatePhoneNumberMetadata operation,
        call the DescribePhoneNumber API.

        Args:
            phone_number_id: The Amazon Resource Name (ARN) or resource ID of the phone number.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException IdempotencyException; ResourceInUseException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException |
                IdempotencyException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_phone_number_metadata(
                phone_number_id, body=body, request_options=request_options
            ),
        )

    async def update_view_metadata(
        self,
        instance_id: str,
        view_id: str,
        *,
        body: ViewsMetadataRequest | ViewsMetadataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the view metadata. Note that either Name or Description must be provided.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The identifier of the view. Both ViewArn and ViewId can be used.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException; ResourceInUseException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException |
                DuplicateResourceException | TooManyRequestsException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_view_metadata(
                instance_id, view_id, body=body, request_options=request_options
            ),
        )

    async def update_workspace_metadata(
        self,
        instance_id: str,
        workspace_id: str,
        *,
        body: WorkspacesMetadataRequest | WorkspacesMetadataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the metadata of a workspace, such as its name and description.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException ResourceNotFoundException ThrottlingException
                ``error`` is ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException |
                DuplicateResourceException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_workspace_metadata(
                instance_id, workspace_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMetadataWithRawResponse:
        return self._with_raw_response


class MetadataWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def update_contact_flow_metadata(
        self,
        instance_id: str,
        contact_flow_id: str,
        *,
        body: ContactFlowsMetadataRequest | ContactFlowsMetadataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactFlowMetadataErrorBody]:
        """Updates metadata about specified flow.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact-flows/{InstanceId}/{ContactFlowId}/metadata"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactFlowId", contact_flow_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowsMetadataRequest | ContactFlowsMetadataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_contact_flow_metadata_error_mapper,
            request_options=request_options,
        )

    def update_contact_flow_module_metadata(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        *,
        body: ContactFlowModulesMetadataRequest | ContactFlowModulesMetadataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactFlowModuleMetadataErrorBody]:
        """Updates metadata about specified flow module.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/metadata"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowModuleId", contact_flow_module_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowModulesMetadataRequest | ContactFlowModulesMetadataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_contact_flow_module_metadata_error_mapper,
            request_options=request_options,
        )

    def update_metric_metadata(
        self,
        instance_id: str,
        metric_id: str,
        *,
        body: MetricsDefinitionsMetadataRequest | MetricsDefinitionsMetadataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateMetricMetadataErrorBody]:
        """Updates the name and/or description of an existing metric in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            metric_id: The identifier of the metric to update. Adding the $SAVED qualifier will update the saved version
                of the metric. Adding $LATEST or omitting a qualifier will update the published version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/metrics/definitions/{InstanceId}/{MetricId}/metadata"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("MetricId", metric_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetricsDefinitionsMetadataRequest | MetricsDefinitionsMetadataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_metric_metadata_error_mapper,
            request_options=request_options,
        )

    def update_phone_number_metadata(
        self,
        phone_number_id: str,
        *,
        body: PhoneNumberMetadataRequest | PhoneNumberMetadataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdatePhoneNumberMetadataErrorBody]:
        """Updates a phone number’s metadata. To verify the status of a previous UpdatePhoneNumberMetadata operation,
        call the DescribePhoneNumber API.

        Args:
            phone_number_id: The Amazon Resource Name (ARN) or resource ID of the phone number.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/phone-number/{PhoneNumberId}/metadata"),
            path_params=[param[str]("PhoneNumberId", phone_number_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PhoneNumberMetadataRequest | PhoneNumberMetadataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=update_phone_number_metadata_error_mapper,
            request_options=request_options,
        )

    def update_view_metadata(
        self,
        instance_id: str,
        view_id: str,
        *,
        body: ViewsMetadataRequest | ViewsMetadataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateViewMetadataErrorBody]:
        """Updates the view metadata. Note that either Name or Description must be provided.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The identifier of the view. Both ViewArn and ViewId can be used.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/views/{InstanceId}/{ViewId}/metadata"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ViewId", view_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ViewsMetadataRequest | ViewsMetadataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_view_metadata_error_mapper,
            request_options=request_options,
        )

    def update_workspace_metadata(
        self,
        instance_id: str,
        workspace_id: str,
        *,
        body: WorkspacesMetadataRequest | WorkspacesMetadataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateWorkspaceMetadataErrorBody]:
        """Updates the metadata of a workspace, such as its name and description.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workspaces/{InstanceId}/{WorkspaceId}/metadata"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("WorkspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesMetadataRequest | WorkspacesMetadataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_workspace_metadata_error_mapper,
            request_options=request_options,
        )


class AsyncMetadataWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def update_contact_flow_metadata(
        self,
        instance_id: str,
        contact_flow_id: str,
        *,
        body: ContactFlowsMetadataRequest | ContactFlowsMetadataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactFlowMetadataErrorBody]:
        """Updates metadata about specified flow.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_id: The identifier of the flow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact-flows/{InstanceId}/{ContactFlowId}/metadata"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactFlowId", contact_flow_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowsMetadataRequest | ContactFlowsMetadataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_contact_flow_metadata_error_mapper,
            request_options=request_options,
        )

    async def update_contact_flow_module_metadata(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        *,
        body: ContactFlowModulesMetadataRequest | ContactFlowModulesMetadataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactFlowModuleMetadataErrorBody]:
        """Updates metadata about specified flow module.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            contact_flow_module_id: The identifier of the flow module.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/metadata"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowModuleId", contact_flow_module_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowModulesMetadataRequest | ContactFlowModulesMetadataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_contact_flow_module_metadata_error_mapper,
            request_options=request_options,
        )

    async def update_metric_metadata(
        self,
        instance_id: str,
        metric_id: str,
        *,
        body: MetricsDefinitionsMetadataRequest | MetricsDefinitionsMetadataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateMetricMetadataErrorBody]:
        """Updates the name and/or description of an existing metric in the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            metric_id: The identifier of the metric to update. Adding the $SAVED qualifier will update the saved version
                of the metric. Adding $LATEST or omitting a qualifier will update the published version.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/metrics/definitions/{InstanceId}/{MetricId}/metadata"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("MetricId", metric_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetricsDefinitionsMetadataRequest | MetricsDefinitionsMetadataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_metric_metadata_error_mapper,
            request_options=request_options,
        )

    async def update_phone_number_metadata(
        self,
        phone_number_id: str,
        *,
        body: PhoneNumberMetadataRequest | PhoneNumberMetadataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, UpdatePhoneNumberMetadataErrorBody]:
        """Updates a phone number’s metadata. To verify the status of a previous UpdatePhoneNumberMetadata operation,
        call the DescribePhoneNumber API.

        Args:
            phone_number_id: The Amazon Resource Name (ARN) or resource ID of the phone number.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/phone-number/{PhoneNumberId}/metadata"),
            path_params=[param[str]("PhoneNumberId", phone_number_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PhoneNumberMetadataRequest | PhoneNumberMetadataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=update_phone_number_metadata_error_mapper,
            request_options=request_options,
        )

    async def update_view_metadata(
        self,
        instance_id: str,
        view_id: str,
        *,
        body: ViewsMetadataRequest | ViewsMetadataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateViewMetadataErrorBody]:
        """Updates the view metadata. Note that either Name or Description must be provided.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instanceId in the ARN of the
                instance.
            view_id: The identifier of the view. Both ViewArn and ViewId can be used.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/views/{InstanceId}/{ViewId}/metadata"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ViewId", view_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ViewsMetadataRequest | ViewsMetadataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_view_metadata_error_mapper,
            request_options=request_options,
        )

    async def update_workspace_metadata(
        self,
        instance_id: str,
        workspace_id: str,
        *,
        body: WorkspacesMetadataRequest | WorkspacesMetadataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateWorkspaceMetadataErrorBody]:
        """Updates the metadata of a workspace, such as its name and description.

        Args:
            instance_id: The identifier of the Amazon Connect instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            workspace_id: The identifier of the workspace.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/workspaces/{InstanceId}/{WorkspaceId}/metadata"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("WorkspaceId", workspace_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[WorkspacesMetadataRequest | WorkspacesMetadataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_workspace_metadata_error_mapper,
            request_options=request_options,
        )
