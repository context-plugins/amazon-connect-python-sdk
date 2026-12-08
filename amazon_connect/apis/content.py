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
from ..errors.update_contact_flow_content_error import (
    UpdateContactFlowContentErrorBody,
    update_contact_flow_content_error_mapper,
)
from ..errors.update_contact_flow_module_content_error import (
    UpdateContactFlowModuleContentErrorBody,
    update_contact_flow_module_content_error_mapper,
)
from ..errors.update_metric_content_error import UpdateMetricContentErrorBody, update_metric_content_error_mapper
from ..models.contact_flow_modules_content_request import (
    ContactFlowModulesContentRequest,
    ContactFlowModulesContentRequestDict,
)
from ..models.contact_flows_content_request import ContactFlowsContentRequest, ContactFlowsContentRequestDict
from ..models.metrics_definitions_content_request import (
    MetricsDefinitionsContentRequest,
    MetricsDefinitionsContentRequestDict,
)
from ..server.server import Server


class Content:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ContentWithRawResponse(client, server, auth)

    def update_contact_flow_content(
        self,
        instance_id: str,
        contact_flow_id: str,
        *,
        body: ContactFlowsContentRequest | ContactFlowsContentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the specified flow. You can also create and update flows using the Connect Customer Flow language.
        Use the $SAVED alias in the request to describe the SAVED content of a Flow. For example,
        arn:aws:.../contact-flow/{id}:$SAVED. After a flow is published, $SAVED needs to be supplied to view saved
        content that has not been published.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            contact_flow_id: The identifier of the flow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidContactFlowException; InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidContactFlowException | ResourceNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_contact_flow_content(
                instance_id, contact_flow_id, body=body, request_options=request_options
            ),
        )

    def update_contact_flow_module_content(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        *,
        body: ContactFlowModulesContentRequest | ContactFlowModulesContentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates specified flow module for the specified Connect Customer instance. Use the $SAVED alias in the
        request to describe the SAVED content of a Flow. For example, arn:aws:.../contact-flow/{id}:$SAVED. After a flow
        is published, $SAVED needs to be supplied to view saved content that has not been published.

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
            ApiError: AccessDeniedException InternalServiceException InvalidContactFlowModuleException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidContactFlowModuleException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.update_contact_flow_module_content(
                instance_id, contact_flow_module_id, body=body, request_options=request_options
            ),
        )

    def update_metric_content(
        self,
        instance_id: str,
        metric_id: str,
        *,
        body: MetricsDefinitionsContentRequest | MetricsDefinitionsContentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the calculation, unit, and/or trend indicator of an existing metric in the specified Connect Customer
        instance.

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
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_metric_content(
                instance_id, metric_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ContentWithRawResponse:
        return self._with_raw_response


class AsyncContent:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncContentWithRawResponse(client, server, auth)

    async def update_contact_flow_content(
        self,
        instance_id: str,
        contact_flow_id: str,
        *,
        body: ContactFlowsContentRequest | ContactFlowsContentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the specified flow. You can also create and update flows using the Connect Customer Flow language.
        Use the $SAVED alias in the request to describe the SAVED content of a Flow. For example,
        arn:aws:.../contact-flow/{id}:$SAVED. After a flow is published, $SAVED needs to be supplied to view saved
        content that has not been published.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            contact_flow_id: The identifier of the flow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidContactFlowException; InvalidParameterException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidContactFlowException | ResourceNotFoundException | ThrottlingException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_contact_flow_content(
                instance_id, contact_flow_id, body=body, request_options=request_options
            ),
        )

    async def update_contact_flow_module_content(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        *,
        body: ContactFlowModulesContentRequest | ContactFlowModulesContentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates specified flow module for the specified Connect Customer instance. Use the $SAVED alias in the
        request to describe the SAVED content of a Flow. For example, arn:aws:.../contact-flow/{id}:$SAVED. After a flow
        is published, $SAVED needs to be supplied to view saved content that has not been published.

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
            ApiError: AccessDeniedException InternalServiceException InvalidContactFlowModuleException;
                InvalidRequestException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidContactFlowModuleException | AccessDeniedException | ResourceNotFoundException |
                ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_contact_flow_module_content(
                instance_id, contact_flow_module_id, body=body, request_options=request_options
            ),
        )

    async def update_metric_content(
        self,
        instance_id: str,
        metric_id: str,
        *,
        body: MetricsDefinitionsContentRequest | MetricsDefinitionsContentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the calculation, unit, and/or trend indicator of an existing metric in the specified Connect Customer
        instance.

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
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_metric_content(
                instance_id, metric_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncContentWithRawResponse:
        return self._with_raw_response


class ContentWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def update_contact_flow_content(
        self,
        instance_id: str,
        contact_flow_id: str,
        *,
        body: ContactFlowsContentRequest | ContactFlowsContentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactFlowContentErrorBody]:
        """Updates the specified flow. You can also create and update flows using the Connect Customer Flow language.
        Use the $SAVED alias in the request to describe the SAVED content of a Flow. For example,
        arn:aws:.../contact-flow/{id}:$SAVED. After a flow is published, $SAVED needs to be supplied to view saved
        content that has not been published.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            contact_flow_id: The identifier of the flow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact-flows/{InstanceId}/{ContactFlowId}/content"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactFlowId", contact_flow_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowsContentRequest | ContactFlowsContentRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_contact_flow_content_error_mapper,
            request_options=request_options,
        )

    def update_contact_flow_module_content(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        *,
        body: ContactFlowModulesContentRequest | ContactFlowModulesContentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactFlowModuleContentErrorBody]:
        """Updates specified flow module for the specified Connect Customer instance. Use the $SAVED alias in the
        request to describe the SAVED content of a Flow. For example, arn:aws:.../contact-flow/{id}:$SAVED. After a flow
        is published, $SAVED needs to be supplied to view saved content that has not been published.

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
            url_template=self._server.default("/contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/content"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowModuleId", contact_flow_module_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowModulesContentRequest | ContactFlowModulesContentRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_contact_flow_module_content_error_mapper,
            request_options=request_options,
        )

    def update_metric_content(
        self,
        instance_id: str,
        metric_id: str,
        *,
        body: MetricsDefinitionsContentRequest | MetricsDefinitionsContentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateMetricContentErrorBody]:
        """Updates the calculation, unit, and/or trend indicator of an existing metric in the specified Connect Customer
        instance.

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
            url_template=self._server.default("/metrics/definitions/{InstanceId}/{MetricId}/content"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("MetricId", metric_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetricsDefinitionsContentRequest | MetricsDefinitionsContentRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_metric_content_error_mapper,
            request_options=request_options,
        )


class AsyncContentWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def update_contact_flow_content(
        self,
        instance_id: str,
        contact_flow_id: str,
        *,
        body: ContactFlowsContentRequest | ContactFlowsContentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactFlowContentErrorBody]:
        """Updates the specified flow. You can also create and update flows using the Connect Customer Flow language.
        Use the $SAVED alias in the request to describe the SAVED content of a Flow. For example,
        arn:aws:.../contact-flow/{id}:$SAVED. After a flow is published, $SAVED needs to be supplied to view saved
        content that has not been published.

        Args:
            instance_id: The identifier of the Connect Customer instance.
            contact_flow_id: The identifier of the flow.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/contact-flows/{InstanceId}/{ContactFlowId}/content"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("ContactFlowId", contact_flow_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowsContentRequest | ContactFlowsContentRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_contact_flow_content_error_mapper,
            request_options=request_options,
        )

    async def update_contact_flow_module_content(
        self,
        instance_id: str,
        contact_flow_module_id: str,
        *,
        body: ContactFlowModulesContentRequest | ContactFlowModulesContentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactFlowModuleContentErrorBody]:
        """Updates specified flow module for the specified Connect Customer instance. Use the $SAVED alias in the
        request to describe the SAVED content of a Flow. For example, arn:aws:.../contact-flow/{id}:$SAVED. After a flow
        is published, $SAVED needs to be supplied to view saved content that has not been published.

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
            url_template=self._server.default("/contact-flow-modules/{InstanceId}/{ContactFlowModuleId}/content"),
            path_params=[
                param[str]("InstanceId", instance_id),
                param[str]("ContactFlowModuleId", contact_flow_module_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ContactFlowModulesContentRequest | ContactFlowModulesContentRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_contact_flow_module_content_error_mapper,
            request_options=request_options,
        )

    async def update_metric_content(
        self,
        instance_id: str,
        metric_id: str,
        *,
        body: MetricsDefinitionsContentRequest | MetricsDefinitionsContentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateMetricContentErrorBody]:
        """Updates the calculation, unit, and/or trend indicator of an existing metric in the specified Connect Customer
        instance.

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
            url_template=self._server.default("/metrics/definitions/{InstanceId}/{MetricId}/content"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("MetricId", metric_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetricsDefinitionsContentRequest | MetricsDefinitionsContentRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_metric_content_error_mapper,
            request_options=request_options,
        )
