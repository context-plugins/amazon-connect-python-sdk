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
from ..errors.create_metric_error import CreateMetricErrorBody, create_metric_error_mapper
from ..errors.delete_metric_error import DeleteMetricErrorBody, delete_metric_error_mapper
from ..errors.describe_metric_error import DescribeMetricErrorBody, describe_metric_error_mapper
from ..errors.get_contact_metrics_error import GetContactMetricsErrorBody, get_contact_metrics_error_mapper
from ..errors.get_current_metric_data_error import GetCurrentMetricDataErrorBody, get_current_metric_data_error_mapper
from ..errors.get_current_user_data_error import GetCurrentUserDataErrorBody, get_current_user_data_error_mapper
from ..errors.get_metric_data_error import GetMetricDataErrorBody, get_metric_data_error_mapper
from ..errors.get_metric_data_v2_error import GetMetricDataV2ErrorBody, get_metric_data_v2_error_mapper
from ..errors.list_metrics_error import ListMetricsErrorBody, list_metrics_error_mapper
from ..models.create_metric_response import CreateMetricResponse
from ..models.describe_metric_response import DescribeMetricResponse
from ..models.enums.type_list_metrics import TypeListMetricsOrStr
from ..models.get_contact_metrics_response import GetContactMetricsResponse
from ..models.get_current_metric_data_response import GetCurrentMetricDataResponse
from ..models.get_current_user_data_response import GetCurrentUserDataResponse
from ..models.get_metric_data_response import GetMetricDataResponse
from ..models.get_metric_data_v2_response import GetMetricDataV2Response
from ..models.list_metrics_response import ListMetricsResponse
from ..models.metrics_contact_request import MetricsContactRequest, MetricsContactRequestDict
from ..models.metrics_current_request import MetricsCurrentRequest, MetricsCurrentRequestDict
from ..models.metrics_data_request import MetricsDataRequest, MetricsDataRequestDict
from ..models.metrics_definitions_request import MetricsDefinitionsRequest, MetricsDefinitionsRequestDict
from ..models.metrics_historical_request import MetricsHistoricalRequest, MetricsHistoricalRequestDict
from ..models.metrics_userdata_request import MetricsUserdataRequest, MetricsUserdataRequestDict
from ..server.server import Server


class Metrics:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MetricsWithRawResponse(client, server, auth)

    def create_metric(
        self,
        instance_id: str,
        *,
        body: MetricsDefinitionsRequest | MetricsDefinitionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateMetricResponse:
        """Creates a new metric definition for the specified Connect Customer instance. You can create custom metrics
        that use formulas referencing existing Amazon Web Services-managed metrics, optionally with filters applied.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException LimitExceededException; ThrottlingException
                ResourceNotFoundException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | DuplicateResourceException | LimitExceededException |
                InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.create_metric(instance_id, body=body, request_options=request_options))

    def delete_metric(
        self, instance_id: str, metric_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an existing metric from the specified Connect Customer instance. This operation fails with
        ResourceConflictException if the metric is currently in use in a dashboard.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            metric_id: The identifier of the metric to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceInUseException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | ResourceInUseException
                | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.delete_metric(instance_id, metric_id, request_options=request_options))

    def describe_metric(
        self, instance_id: str, metric_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeMetricResponse:
        """Retrieves the full definition of an existing metric from the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            metric_id: The identifier of the metric to describe. Adding the $SAVED qualifier will describe the saved
                version of the metric. Adding $LATEST or omitting a qualifier will describe the published version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServiceException |
                RawError``."""
        return unwrap(self._with_raw_response.describe_metric(instance_id, metric_id, request_options=request_options))

    def get_contact_metrics(
        self,
        *,
        body: MetricsContactRequest | MetricsContactRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetContactMetricsResponse:
        """Retrieves contact metric data for a specified contact. Use cases Following are common use cases for position
        in queue and estimated wait time: Customer-Facing Wait Time Announcements - Display or announce the estimated
        wait time and position in queue to customers before or during their queue experience. Callback Offerings - Offer
        customers a callback option when the estimated wait time or position in queue exceeds a defined threshold. Queue
        Routing Decisions - Route incoming contacts to less congested queues by comparing estimated wait time and
        position in queue across multiple queues. Self-Service Deflection - Redirect customers to self-service options
        like chatbots or FAQs when estimated wait time is high or position in queue is unfavorable. Important things to
        know Metrics are only available while the contact is actively in queue. For more information, see the Position
        in queue metric in the Connect Customer Administrator Guide. Endpoints: See Connect Customer endpoints and
        quotas.

        Args:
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
        return unwrap(self._with_raw_response.get_contact_metrics(body=body, request_options=request_options))

    def get_current_metric_data(
        self,
        instance_id: str,
        *,
        body: MetricsCurrentRequest | MetricsCurrentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCurrentMetricDataResponse:
        """Gets the real-time metric data from the specified Connect Customer instance. For a description of each
        metric, see Metrics definitions in the Connect Customer Administrator Guide. When you make a successful API
        request, you can expect the following metric values in the response: Metric value is null: The calculation
        cannot be performed due to divide by zero or insufficient data Metric value is a number (including 0) of defined
        type: The number provided is the calculation result MetricResult list is empty: The request cannot find any data
        in the system The following guidelines can help you work with the API: Each dimension in the metric response
        must contain a value Each item in MetricResult must include all requested metrics If the response is slow due to
        large result sets, try these approaches: Add filters to reduce the amount of data returned

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.get_current_metric_data(instance_id, body=body, request_options=request_options)
        )

    def get_current_user_data(
        self,
        instance_id: str,
        *,
        body: MetricsUserdataRequest | MetricsUserdataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCurrentUserDataResponse:
        """Gets the real-time active user data from the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.get_current_user_data(instance_id, body=body, request_options=request_options)
        )

    def get_metric_data(
        self,
        instance_id: str,
        *,
        body: MetricsHistoricalRequest | MetricsHistoricalRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetMetricDataResponse:
        """Gets historical metric data from the specified Connect Customer instance. For a description of each
        historical metric, see Metrics definitions in the Connect Customer Administrator Guide. We recommend using the
        GetMetricDataV2 API. It provides more flexibility, features, and the ability to query longer time ranges than
        GetMetricData. Use it to retrieve historical agent and contact metrics for the last 3 months, at varying
        intervals. You can also use it to build custom dashboards to measure historical queue and agent performance. For
        example, you can track the number of incoming contacts for the last 7 days, with data split by day, to see how
        contact volume changed per day of the week.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.get_metric_data(instance_id, body=body, request_options=request_options))

    def get_metric_data_v2(
        self,
        *,
        body: MetricsDataRequest | MetricsDataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetMetricDataV2Response:
        """Gets metric data from the specified Connect Customer instance. GetMetricDataV2 offers more features than
        GetMetricData, the previous version of this API. It has new metrics, offers filtering at a metric level, and
        offers the ability to filter and group data by channels, queues, routing profiles, agents, and agent hierarchy
        levels. It can retrieve historical data for the last 3 months, at varying intervals. It does not support agent
        queues. For a description of the historical metrics that are supported by GetMetricDataV2 and GetMetricData, see
        Metrics definitions in the Connect Customer Administrator Guide. When you make a successful API request, you can
        expect the following metric values in the response: Metric value is null: The calculation cannot be performed
        due to divide by zero or insufficient data Metric value is a number (including 0) of defined type: The number
        provided is the calculation result MetricResult list is empty: The request cannot find any data in the system
        The following guidelines can help you work with the API: Each dimension in the metric response must contain a
        value Each item in MetricResult must include all requested metrics If the response is slow due to

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(self._with_raw_response.get_metric_data_v2(body=body, request_options=request_options))

    def list_metrics(
        self,
        instance_id: str,
        *,
        type_: TypeListMetricsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListMetricsResponse:
        """Retrieves a paginated list of metric summaries for the specified Connect Customer instance. Use pagination to
        ensure that the operation returns quickly and successfully.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            type_: The type of metrics to list. Valid values: AWS_MANAGED | CUSTOMER_MANAGED.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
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
            self._with_raw_response.list_metrics(
                instance_id,
                type_=type_,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> MetricsWithRawResponse:
        return self._with_raw_response


class AsyncMetrics:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMetricsWithRawResponse(client, server, auth)

    async def create_metric(
        self,
        instance_id: str,
        *,
        body: MetricsDefinitionsRequest | MetricsDefinitionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateMetricResponse:
        """Creates a new metric definition for the specified Connect Customer instance. You can create custom metrics
        that use formulas referencing existing Amazon Web Services-managed metrics, optionally with filters applied.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DuplicateResourceException InternalServiceException
                InvalidParameterException; InvalidRequestException LimitExceededException; ThrottlingException
                ResourceNotFoundException ``error`` is ``InvalidParameterException | AccessDeniedException |
                ResourceNotFoundException | DuplicateResourceException | LimitExceededException |
                InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_metric(instance_id, body=body, request_options=request_options)
        )

    async def delete_metric(
        self, instance_id: str, metric_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes an existing metric from the specified Connect Customer instance. This operation fails with
        ResourceConflictException if the metric is currently in use in a dashboard.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            metric_id: The identifier of the metric to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceInUseException ResourceNotFoundException ThrottlingException ``error`` is
                ``InvalidParameterException | AccessDeniedException | ResourceNotFoundException | ResourceInUseException
                | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_metric(instance_id, metric_id, request_options=request_options)
        )

    async def describe_metric(
        self, instance_id: str, metric_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeMetricResponse:
        """Retrieves the full definition of an existing metric from the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            metric_id: The identifier of the metric to describe. Adding the $SAVED qualifier will describe the saved
                version of the metric. Adding $LATEST or omitting a qualifier will describe the published version.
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
            await self._with_raw_response.describe_metric(instance_id, metric_id, request_options=request_options)
        )

    async def get_contact_metrics(
        self,
        *,
        body: MetricsContactRequest | MetricsContactRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetContactMetricsResponse:
        """Retrieves contact metric data for a specified contact. Use cases Following are common use cases for position
        in queue and estimated wait time: Customer-Facing Wait Time Announcements - Display or announce the estimated
        wait time and position in queue to customers before or during their queue experience. Callback Offerings - Offer
        customers a callback option when the estimated wait time or position in queue exceeds a defined threshold. Queue
        Routing Decisions - Route incoming contacts to less congested queues by comparing estimated wait time and
        position in queue across multiple queues. Self-Service Deflection - Redirect customers to self-service options
        like chatbots or FAQs when estimated wait time is high or position in queue is unfavorable. Important things to
        know Metrics are only available while the contact is actively in queue. For more information, see the Position
        in queue metric in the Connect Customer Administrator Guide. Endpoints: See Connect Customer endpoints and
        quotas.

        Args:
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
        return unwrap(await self._with_raw_response.get_contact_metrics(body=body, request_options=request_options))

    async def get_current_metric_data(
        self,
        instance_id: str,
        *,
        body: MetricsCurrentRequest | MetricsCurrentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCurrentMetricDataResponse:
        """Gets the real-time metric data from the specified Connect Customer instance. For a description of each
        metric, see Metrics definitions in the Connect Customer Administrator Guide. When you make a successful API
        request, you can expect the following metric values in the response: Metric value is null: The calculation
        cannot be performed due to divide by zero or insufficient data Metric value is a number (including 0) of defined
        type: The number provided is the calculation result MetricResult list is empty: The request cannot find any data
        in the system The following guidelines can help you work with the API: Each dimension in the metric response
        must contain a value Each item in MetricResult must include all requested metrics If the response is slow due to
        large result sets, try these approaches: Add filters to reduce the amount of data returned

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_current_metric_data(
                instance_id, body=body, request_options=request_options
            ),
        )

    async def get_current_user_data(
        self,
        instance_id: str,
        *,
        body: MetricsUserdataRequest | MetricsUserdataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCurrentUserDataResponse:
        """Gets the real-time active user data from the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_current_user_data(instance_id, body=body, request_options=request_options)
        )

    async def get_metric_data(
        self,
        instance_id: str,
        *,
        body: MetricsHistoricalRequest | MetricsHistoricalRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetMetricDataResponse:
        """Gets historical metric data from the specified Connect Customer instance. For a description of each
        historical metric, see Metrics definitions in the Connect Customer Administrator Guide. We recommend using the
        GetMetricDataV2 API. It provides more flexibility, features, and the ability to query longer time ranges than
        GetMetricData. Use it to retrieve historical agent and contact metrics for the last 3 months, at varying
        intervals. You can also use it to build custom dashboards to measure historical queue and agent performance. For
        example, you can track the number of incoming contacts for the last 7 days, with data split by day, to see how
        contact volume changed per day of the week.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_metric_data(instance_id, body=body, request_options=request_options)
        )

    async def get_metric_data_v2(
        self,
        *,
        body: MetricsDataRequest | MetricsDataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetMetricDataV2Response:
        """Gets metric data from the specified Connect Customer instance. GetMetricDataV2 offers more features than
        GetMetricData, the previous version of this API. It has new metrics, offers filtering at a metric level, and
        offers the ability to filter and group data by channels, queues, routing profiles, agents, and agent hierarchy
        levels. It can retrieve historical data for the last 3 months, at varying intervals. It does not support agent
        queues. For a description of the historical metrics that are supported by GetMetricDataV2 and GetMetricData, see
        Metrics definitions in the Connect Customer Administrator Guide. When you make a successful API request, you can
        expect the following metric values in the response: Metric value is null: The calculation cannot be performed
        due to divide by zero or insufficient data Metric value is a number (including 0) of defined type: The number
        provided is the calculation result MetricResult list is empty: The request cannot find any data in the system
        The following guidelines can help you work with the API: Each dimension in the metric response must contain a
        value Each item in MetricResult must include all requested metrics If the response is slow due to

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(await self._with_raw_response.get_metric_data_v2(body=body, request_options=request_options))

    async def list_metrics(
        self,
        instance_id: str,
        *,
        type_: TypeListMetricsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListMetricsResponse:
        """Retrieves a paginated list of metric summaries for the specified Connect Customer instance. Use pagination to
        ensure that the operation returns quickly and successfully.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            type_: The type of metrics to list. Valid values: AWS_MANAGED | CUSTOMER_MANAGED.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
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
            await self._with_raw_response.list_metrics(
                instance_id,
                type_=type_,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMetricsWithRawResponse:
        return self._with_raw_response


class MetricsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_metric(
        self,
        instance_id: str,
        *,
        body: MetricsDefinitionsRequest | MetricsDefinitionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMetricResponse, CreateMetricErrorBody]:
        """Creates a new metric definition for the specified Connect Customer instance. You can create custom metrics
        that use formulas referencing existing Amazon Web Services-managed metrics, optionally with filters applied.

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
            url_template=self._server.default("/metrics/definitions/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetricsDefinitionsRequest | MetricsDefinitionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateMetricResponse],
            error_mapper=create_metric_error_mapper,
            request_options=request_options,
        )

    def delete_metric(
        self, instance_id: str, metric_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteMetricErrorBody]:
        """Deletes an existing metric from the specified Connect Customer instance. This operation fails with
        ResourceConflictException if the metric is currently in use in a dashboard.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            metric_id: The identifier of the metric to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/metrics/definitions/{InstanceId}/{MetricId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("MetricId", metric_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_metric_error_mapper,
            request_options=request_options,
        )

    def describe_metric(
        self, instance_id: str, metric_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeMetricResponse, DescribeMetricErrorBody]:
        """Retrieves the full definition of an existing metric from the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            metric_id: The identifier of the metric to describe. Adding the $SAVED qualifier will describe the saved
                version of the metric. Adding $LATEST or omitting a qualifier will describe the published version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/metrics/definitions/{InstanceId}/{MetricId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("MetricId", metric_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeMetricResponse],
            error_mapper=describe_metric_error_mapper,
            request_options=request_options,
        )

    def get_contact_metrics(
        self,
        *,
        body: MetricsContactRequest | MetricsContactRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetContactMetricsResponse, GetContactMetricsErrorBody]:
        """Retrieves contact metric data for a specified contact. Use cases Following are common use cases for position
        in queue and estimated wait time: Customer-Facing Wait Time Announcements - Display or announce the estimated
        wait time and position in queue to customers before or during their queue experience. Callback Offerings - Offer
        customers a callback option when the estimated wait time or position in queue exceeds a defined threshold. Queue
        Routing Decisions - Route incoming contacts to less congested queues by comparing estimated wait time and
        position in queue across multiple queues. Self-Service Deflection - Redirect customers to self-service options
        like chatbots or FAQs when estimated wait time is high or position in queue is unfavorable. Important things to
        know Metrics are only available while the contact is actively in queue. For more information, see the Position
        in queue metric in the Connect Customer Administrator Guide. Endpoints: See Connect Customer endpoints and
        quotas.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/metrics/contact"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetricsContactRequest | MetricsContactRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetContactMetricsResponse],
            error_mapper=get_contact_metrics_error_mapper,
            request_options=request_options,
        )

    def get_current_metric_data(
        self,
        instance_id: str,
        *,
        body: MetricsCurrentRequest | MetricsCurrentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCurrentMetricDataResponse, GetCurrentMetricDataErrorBody]:
        """Gets the real-time metric data from the specified Connect Customer instance. For a description of each
        metric, see Metrics definitions in the Connect Customer Administrator Guide. When you make a successful API
        request, you can expect the following metric values in the response: Metric value is null: The calculation
        cannot be performed due to divide by zero or insufficient data Metric value is a number (including 0) of defined
        type: The number provided is the calculation result MetricResult list is empty: The request cannot find any data
        in the system The following guidelines can help you work with the API: Each dimension in the metric response
        must contain a value Each item in MetricResult must include all requested metrics If the response is slow due to
        large result sets, try these approaches: Add filters to reduce the amount of data returned

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/metrics/current/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetricsCurrentRequest | MetricsCurrentRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCurrentMetricDataResponse],
            error_mapper=get_current_metric_data_error_mapper,
            request_options=request_options,
        )

    def get_current_user_data(
        self,
        instance_id: str,
        *,
        body: MetricsUserdataRequest | MetricsUserdataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCurrentUserDataResponse, GetCurrentUserDataErrorBody]:
        """Gets the real-time active user data from the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/metrics/userdata/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetricsUserdataRequest | MetricsUserdataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCurrentUserDataResponse],
            error_mapper=get_current_user_data_error_mapper,
            request_options=request_options,
        )

    def get_metric_data(
        self,
        instance_id: str,
        *,
        body: MetricsHistoricalRequest | MetricsHistoricalRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMetricDataResponse, GetMetricDataErrorBody]:
        """Gets historical metric data from the specified Connect Customer instance. For a description of each
        historical metric, see Metrics definitions in the Connect Customer Administrator Guide. We recommend using the
        GetMetricDataV2 API. It provides more flexibility, features, and the ability to query longer time ranges than
        GetMetricData. Use it to retrieve historical agent and contact metrics for the last 3 months, at varying
        intervals. You can also use it to build custom dashboards to measure historical queue and agent performance. For
        example, you can track the number of incoming contacts for the last 7 days, with data split by day, to see how
        contact volume changed per day of the week.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/metrics/historical/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetricsHistoricalRequest | MetricsHistoricalRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMetricDataResponse],
            error_mapper=get_metric_data_error_mapper,
            request_options=request_options,
        )

    def get_metric_data_v2(
        self,
        *,
        body: MetricsDataRequest | MetricsDataRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMetricDataV2Response, GetMetricDataV2ErrorBody]:
        """Gets metric data from the specified Connect Customer instance. GetMetricDataV2 offers more features than
        GetMetricData, the previous version of this API. It has new metrics, offers filtering at a metric level, and
        offers the ability to filter and group data by channels, queues, routing profiles, agents, and agent hierarchy
        levels. It can retrieve historical data for the last 3 months, at varying intervals. It does not support agent
        queues. For a description of the historical metrics that are supported by GetMetricDataV2 and GetMetricData, see
        Metrics definitions in the Connect Customer Administrator Guide. When you make a successful API request, you can
        expect the following metric values in the response: Metric value is null: The calculation cannot be performed
        due to divide by zero or insufficient data Metric value is a number (including 0) of defined type: The number
        provided is the calculation result MetricResult list is empty: The request cannot find any data in the system
        The following guidelines can help you work with the API: Each dimension in the metric response must contain a
        value Each item in MetricResult must include all requested metrics If the response is slow due to

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/metrics/data"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetricsDataRequest | MetricsDataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetMetricDataV2Response],
            error_mapper=get_metric_data_v2_error_mapper,
            request_options=request_options,
        )

    def list_metrics(
        self,
        instance_id: str,
        *,
        type_: TypeListMetricsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMetricsResponse, ListMetricsErrorBody]:
        """Retrieves a paginated list of metric summaries for the specified Connect Customer instance. Use pagination to
        ensure that the operation returns quickly and successfully.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            type_: The type of metrics to list. Valid values: AWS_MANAGED | CUSTOMER_MANAGED.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/metrics/definitions/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[
                param[TypeListMetricsOrStr | None]("type", type_),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListMetricsResponse],
            error_mapper=list_metrics_error_mapper,
            request_options=request_options,
        )


class AsyncMetricsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_metric(
        self,
        instance_id: str,
        *,
        body: MetricsDefinitionsRequest | MetricsDefinitionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateMetricResponse, CreateMetricErrorBody]:
        """Creates a new metric definition for the specified Connect Customer instance. You can create custom metrics
        that use formulas referencing existing Amazon Web Services-managed metrics, optionally with filters applied.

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
            url_template=self._server.default("/metrics/definitions/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetricsDefinitionsRequest | MetricsDefinitionsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateMetricResponse],
            error_mapper=create_metric_error_mapper,
            request_options=request_options,
        )

    async def delete_metric(
        self, instance_id: str, metric_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteMetricErrorBody]:
        """Deletes an existing metric from the specified Connect Customer instance. This operation fails with
        ResourceConflictException if the metric is currently in use in a dashboard.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            metric_id: The identifier of the metric to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/metrics/definitions/{InstanceId}/{MetricId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("MetricId", metric_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_metric_error_mapper,
            request_options=request_options,
        )

    async def describe_metric(
        self, instance_id: str, metric_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeMetricResponse, DescribeMetricErrorBody]:
        """Retrieves the full definition of an existing metric from the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            metric_id: The identifier of the metric to describe. Adding the $SAVED qualifier will describe the saved
                version of the metric. Adding $LATEST or omitting a qualifier will describe the published version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/metrics/definitions/{InstanceId}/{MetricId}"),
            path_params=[param[str]("InstanceId", instance_id), param[str]("MetricId", metric_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeMetricResponse],
            error_mapper=describe_metric_error_mapper,
            request_options=request_options,
        )

    async def get_contact_metrics(
        self,
        *,
        body: MetricsContactRequest | MetricsContactRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetContactMetricsResponse, GetContactMetricsErrorBody]:
        """Retrieves contact metric data for a specified contact. Use cases Following are common use cases for position
        in queue and estimated wait time: Customer-Facing Wait Time Announcements - Display or announce the estimated
        wait time and position in queue to customers before or during their queue experience. Callback Offerings - Offer
        customers a callback option when the estimated wait time or position in queue exceeds a defined threshold. Queue
        Routing Decisions - Route incoming contacts to less congested queues by comparing estimated wait time and
        position in queue across multiple queues. Self-Service Deflection - Redirect customers to self-service options
        like chatbots or FAQs when estimated wait time is high or position in queue is unfavorable. Important things to
        know Metrics are only available while the contact is actively in queue. For more information, see the Position
        in queue metric in the Connect Customer Administrator Guide. Endpoints: See Connect Customer endpoints and
        quotas.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/metrics/contact"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetricsContactRequest | MetricsContactRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetContactMetricsResponse],
            error_mapper=get_contact_metrics_error_mapper,
            request_options=request_options,
        )

    async def get_current_metric_data(
        self,
        instance_id: str,
        *,
        body: MetricsCurrentRequest | MetricsCurrentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCurrentMetricDataResponse, GetCurrentMetricDataErrorBody]:
        """Gets the real-time metric data from the specified Connect Customer instance. For a description of each
        metric, see Metrics definitions in the Connect Customer Administrator Guide. When you make a successful API
        request, you can expect the following metric values in the response: Metric value is null: The calculation
        cannot be performed due to divide by zero or insufficient data Metric value is a number (including 0) of defined
        type: The number provided is the calculation result MetricResult list is empty: The request cannot find any data
        in the system The following guidelines can help you work with the API: Each dimension in the metric response
        must contain a value Each item in MetricResult must include all requested metrics If the response is slow due to
        large result sets, try these approaches: Add filters to reduce the amount of data returned

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/metrics/current/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetricsCurrentRequest | MetricsCurrentRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCurrentMetricDataResponse],
            error_mapper=get_current_metric_data_error_mapper,
            request_options=request_options,
        )

    async def get_current_user_data(
        self,
        instance_id: str,
        *,
        body: MetricsUserdataRequest | MetricsUserdataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCurrentUserDataResponse, GetCurrentUserDataErrorBody]:
        """Gets the real-time active user data from the specified Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/metrics/userdata/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetricsUserdataRequest | MetricsUserdataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCurrentUserDataResponse],
            error_mapper=get_current_user_data_error_mapper,
            request_options=request_options,
        )

    async def get_metric_data(
        self,
        instance_id: str,
        *,
        body: MetricsHistoricalRequest | MetricsHistoricalRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMetricDataResponse, GetMetricDataErrorBody]:
        """Gets historical metric data from the specified Connect Customer instance. For a description of each
        historical metric, see Metrics definitions in the Connect Customer Administrator Guide. We recommend using the
        GetMetricDataV2 API. It provides more flexibility, features, and the ability to query longer time ranges than
        GetMetricData. Use it to retrieve historical agent and contact metrics for the last 3 months, at varying
        intervals. You can also use it to build custom dashboards to measure historical queue and agent performance. For
        example, you can track the number of incoming contacts for the last 7 days, with data split by day, to see how
        contact volume changed per day of the week.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/metrics/historical/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetricsHistoricalRequest | MetricsHistoricalRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMetricDataResponse],
            error_mapper=get_metric_data_error_mapper,
            request_options=request_options,
        )

    async def get_metric_data_v2(
        self,
        *,
        body: MetricsDataRequest | MetricsDataRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetMetricDataV2Response, GetMetricDataV2ErrorBody]:
        """Gets metric data from the specified Connect Customer instance. GetMetricDataV2 offers more features than
        GetMetricData, the previous version of this API. It has new metrics, offers filtering at a metric level, and
        offers the ability to filter and group data by channels, queues, routing profiles, agents, and agent hierarchy
        levels. It can retrieve historical data for the last 3 months, at varying intervals. It does not support agent
        queues. For a description of the historical metrics that are supported by GetMetricDataV2 and GetMetricData, see
        Metrics definitions in the Connect Customer Administrator Guide. When you make a successful API request, you can
        expect the following metric values in the response: Metric value is null: The calculation cannot be performed
        due to divide by zero or insufficient data Metric value is a number (including 0) of defined type: The number
        provided is the calculation result MetricResult list is empty: The request cannot find any data in the system
        The following guidelines can help you work with the API: Each dimension in the metric response must contain a
        value Each item in MetricResult must include all requested metrics If the response is slow due to

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/metrics/data"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetricsDataRequest | MetricsDataRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetMetricDataV2Response],
            error_mapper=get_metric_data_v2_error_mapper,
            request_options=request_options,
        )

    async def list_metrics(
        self,
        instance_id: str,
        *,
        type_: TypeListMetricsOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListMetricsResponse, ListMetricsErrorBody]:
        """Retrieves a paginated list of metric summaries for the specified Connect Customer instance. Use pagination to
        ensure that the operation returns quickly and successfully.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            type_: The type of metrics to list. Valid values: AWS_MANAGED | CUSTOMER_MANAGED.
            max_results: The maximum number of results to return per page.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/metrics/definitions/{InstanceId}"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[
                param[TypeListMetricsOrStr | None]("type", type_),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListMetricsResponse],
            error_mapper=list_metrics_error_mapper,
            request_options=request_options,
        )
