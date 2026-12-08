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
from ..errors.associate_analytics_data_set_error import (
    AssociateAnalyticsDataSetErrorBody,
    associate_analytics_data_set_error_mapper,
)
from ..errors.batch_associate_analytics_data_set_error import (
    BatchAssociateAnalyticsDataSetErrorBody,
    batch_associate_analytics_data_set_error_mapper,
)
from ..errors.batch_disassociate_analytics_data_set_error import (
    BatchDisassociateAnalyticsDataSetErrorBody,
    batch_disassociate_analytics_data_set_error_mapper,
)
from ..errors.create_data_integration_association_error import (
    CreateDataIntegrationAssociationErrorBody,
    create_data_integration_association_error_mapper,
)
from ..errors.disassociate_analytics_data_set_error import (
    DisassociateAnalyticsDataSetErrorBody,
    disassociate_analytics_data_set_error_mapper,
)
from ..errors.list_analytics_data_associations_error import (
    ListAnalyticsDataAssociationsErrorBody,
    list_analytics_data_associations_error_mapper,
)
from ..errors.list_application_associations_error import (
    ListApplicationAssociationsErrorBody,
    list_application_associations_error_mapper,
)
from ..errors.list_data_integration_associations_error import (
    ListDataIntegrationAssociationsErrorBody,
    list_data_integration_associations_error_mapper,
)
from ..errors.list_event_integration_associations_error import (
    ListEventIntegrationAssociationsErrorBody,
    list_event_integration_associations_error_mapper,
)
from ..errors.update_data_integration_association_error import (
    UpdateDataIntegrationAssociationErrorBody,
    update_data_integration_association_error_mapper,
)
from ..models.analytics_data_instance_association_request import (
    AnalyticsDataInstanceAssociationRequest,
    AnalyticsDataInstanceAssociationRequestDict,
)
from ..models.analytics_data_instance_association_request_disassociate_analytics_data_set import (
    AnalyticsDataInstanceAssociationRequestDisassociateAnalyticsDataSet,
    AnalyticsDataInstanceAssociationRequestDisassociateAnalyticsDataSetDict,
)
from ..models.analytics_data_instance_associations_request import (
    AnalyticsDataInstanceAssociationsRequest,
    AnalyticsDataInstanceAssociationsRequestDict,
)
from ..models.analytics_data_instance_associations_request_batch_disassociate_analytics_data_set import (
    AnalyticsDataInstanceAssociationsRequestBatchDisassociateAnalyticsDataSet,
    AnalyticsDataInstanceAssociationsRequestBatchDisassociateAnalyticsDataSetDict,
)
from ..models.associate_analytics_data_set_response import AssociateAnalyticsDataSetResponse
from ..models.batch_associate_analytics_data_set_response import BatchAssociateAnalyticsDataSetResponse
from ..models.batch_disassociate_analytics_data_set_response import BatchDisassociateAnalyticsDataSetResponse
from ..models.create_data_integration_association_response import CreateDataIntegrationAssociationResponse
from ..models.data_integrations_associations_request import (
    DataIntegrationsAssociationsRequest,
    DataIntegrationsAssociationsRequestDict,
)
from ..models.data_integrations_associations_request_update_data_integration_association import (
    DataIntegrationsAssociationsRequestUpdateDataIntegrationAssociation,
    DataIntegrationsAssociationsRequestUpdateDataIntegrationAssociationDict,
)
from ..models.list_analytics_data_associations_response import ListAnalyticsDataAssociationsResponse
from ..models.list_application_associations_response import ListApplicationAssociationsResponse
from ..models.list_data_integration_associations_response import ListDataIntegrationAssociationsResponse
from ..models.list_event_integration_associations_response import ListEventIntegrationAssociationsResponse
from ..server.server import Server


class Association:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AssociationWithRawResponse(client, server, auth)

    def associate_analytics_data_set(
        self,
        instance_id: str,
        *,
        body: AnalyticsDataInstanceAssociationRequest | AnalyticsDataInstanceAssociationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssociateAnalyticsDataSetResponse:
        """Associates the specified dataset for a Connect Customer instance with the target account. You can associate
        only one dataset in a single call.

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
            self._with_raw_response.associate_analytics_data_set(
                instance_id, body=body, request_options=request_options
            ),
        )

    def batch_associate_analytics_data_set(
        self,
        instance_id: str,
        *,
        body: AnalyticsDataInstanceAssociationsRequest | AnalyticsDataInstanceAssociationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchAssociateAnalyticsDataSetResponse:
        """Associates a list of analytics datasets for a given Connect Customer instance to a target account. You can
        associate multiple datasets in a single call.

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
            self._with_raw_response.batch_associate_analytics_data_set(
                instance_id, body=body, request_options=request_options
            ),
        )

    def batch_disassociate_analytics_data_set(
        self,
        instance_id: str,
        *,
        body: (
            AnalyticsDataInstanceAssociationsRequestBatchDisassociateAnalyticsDataSet
            | AnalyticsDataInstanceAssociationsRequestBatchDisassociateAnalyticsDataSetDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchDisassociateAnalyticsDataSetResponse:
        """Removes a list of analytics datasets associated with a given Connect Customer instance. You can disassociate
        multiple datasets in a single call.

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
            self._with_raw_response.batch_disassociate_analytics_data_set(
                instance_id, body=body, request_options=request_options
            ),
        )

    def create_data_integration_association(
        self,
        data_integration_identifier: str,
        *,
        body: DataIntegrationsAssociationsRequest | DataIntegrationsAssociationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDataIntegrationAssociationResponse:
        """Creates and persists a DataIntegrationAssociation resource.

        Args:
            data_integration_identifier: A unique identifier for the DataIntegration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ResourceQuotaExceededException; ThrottlingException ``error`` is
                ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ResourceQuotaExceededException | InternalServiceError |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_data_integration_association(
                data_integration_identifier, body=body, request_options=request_options
            ),
        )

    def disassociate_analytics_data_set(
        self,
        instance_id: str,
        *,
        body: (
            AnalyticsDataInstanceAssociationRequestDisassociateAnalyticsDataSet
            | AnalyticsDataInstanceAssociationRequestDisassociateAnalyticsDataSetDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Removes the dataset ID associated with a given Connect Customer instance.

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
            self._with_raw_response.disassociate_analytics_data_set(
                instance_id, body=body, request_options=request_options
            ),
        )

    def list_analytics_data_associations(
        self,
        instance_id: str,
        *,
        data_set_id: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAnalyticsDataAssociationsResponse:
        """Lists the association status of requested dataset ID for a given Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            data_set_id: The identifier of the dataset to get the association status.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            self._with_raw_response.list_analytics_data_associations(
                instance_id,
                data_set_id=data_set_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_application_associations(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListApplicationAssociationsResponse:
        """Returns a paginated list of application associations for an application.

        Args:
            application_id: A unique identifier for the Application.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ThrottlingException | InternalServiceError | RawError``."""
        return unwrap(
            self._with_raw_response.list_application_associations(
                application_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_data_integration_associations(
        self,
        data_integration_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDataIntegrationAssociationsResponse:
        """Returns a paginated list of DataIntegration associations in the account. You cannot create a DataIntegration
        association for a DataIntegration that has been previously associated. Use a different DataIntegration, or
        recreate the DataIntegration using the CreateDataIntegration API.

        Args:
            data_integration_identifier: A unique identifier for the DataIntegration.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ThrottlingException | InternalServiceError | RawError``."""
        return unwrap(
            self._with_raw_response.list_data_integration_associations(
                data_integration_identifier,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_event_integration_associations(
        self,
        event_integration_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEventIntegrationAssociationsResponse:
        """Returns a paginated list of event integration associations in the account.

        Args:
            event_integration_name: The name of the event integration.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ThrottlingException | InternalServiceError | RawError``."""
        return unwrap(
            self._with_raw_response.list_event_integration_associations(
                event_integration_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def update_data_integration_association(
        self,
        data_integration_identifier: str,
        data_integration_association_identifier: str,
        *,
        body: (
            DataIntegrationsAssociationsRequestUpdateDataIntegrationAssociation
            | DataIntegrationsAssociationsRequestUpdateDataIntegrationAssociationDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates and persists a DataIntegrationAssociation resource. Updating a DataIntegrationAssociation with
        ExecutionConfiguration will rerun the on-demand job.

        Args:
            data_integration_identifier: A unique identifier for the DataIntegration.
            data_integration_association_identifier: A unique identifier. of the DataIntegrationAssociation resource
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ThrottlingException | InternalServiceError | RawError``."""
        return unwrap(
            self._with_raw_response.update_data_integration_association(
                data_integration_identifier,
                data_integration_association_identifier,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AssociationWithRawResponse:
        return self._with_raw_response


class AsyncAssociation:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAssociationWithRawResponse(client, server, auth)

    async def associate_analytics_data_set(
        self,
        instance_id: str,
        *,
        body: AnalyticsDataInstanceAssociationRequest | AnalyticsDataInstanceAssociationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssociateAnalyticsDataSetResponse:
        """Associates the specified dataset for a Connect Customer instance with the target account. You can associate
        only one dataset in a single call.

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
            await self._with_raw_response.associate_analytics_data_set(
                instance_id, body=body, request_options=request_options
            ),
        )

    async def batch_associate_analytics_data_set(
        self,
        instance_id: str,
        *,
        body: AnalyticsDataInstanceAssociationsRequest | AnalyticsDataInstanceAssociationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchAssociateAnalyticsDataSetResponse:
        """Associates a list of analytics datasets for a given Connect Customer instance to a target account. You can
        associate multiple datasets in a single call.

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
            await self._with_raw_response.batch_associate_analytics_data_set(
                instance_id, body=body, request_options=request_options
            ),
        )

    async def batch_disassociate_analytics_data_set(
        self,
        instance_id: str,
        *,
        body: (
            AnalyticsDataInstanceAssociationsRequestBatchDisassociateAnalyticsDataSet
            | AnalyticsDataInstanceAssociationsRequestBatchDisassociateAnalyticsDataSetDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchDisassociateAnalyticsDataSetResponse:
        """Removes a list of analytics datasets associated with a given Connect Customer instance. You can disassociate
        multiple datasets in a single call.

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
            await self._with_raw_response.batch_disassociate_analytics_data_set(
                instance_id, body=body, request_options=request_options
            ),
        )

    async def create_data_integration_association(
        self,
        data_integration_identifier: str,
        *,
        body: DataIntegrationsAssociationsRequest | DataIntegrationsAssociationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDataIntegrationAssociationResponse:
        """Creates and persists a DataIntegrationAssociation resource.

        Args:
            data_integration_identifier: A unique identifier for the DataIntegration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ResourceQuotaExceededException; ThrottlingException ``error`` is
                ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ResourceQuotaExceededException | InternalServiceError |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_data_integration_association(
                data_integration_identifier, body=body, request_options=request_options
            ),
        )

    async def disassociate_analytics_data_set(
        self,
        instance_id: str,
        *,
        body: (
            AnalyticsDataInstanceAssociationRequestDisassociateAnalyticsDataSet
            | AnalyticsDataInstanceAssociationRequestDisassociateAnalyticsDataSetDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Removes the dataset ID associated with a given Connect Customer instance.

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
            await self._with_raw_response.disassociate_analytics_data_set(
                instance_id, body=body, request_options=request_options
            ),
        )

    async def list_analytics_data_associations(
        self,
        instance_id: str,
        *,
        data_set_id: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAnalyticsDataAssociationsResponse:
        """Lists the association status of requested dataset ID for a given Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            data_set_id: The identifier of the dataset to get the association status.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServiceException InvalidParameterException; InvalidRequestException
                ResourceNotFoundException ThrottlingException ``error`` is ``InvalidParameterException |
                ResourceNotFoundException | ThrottlingException | InternalServiceException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_analytics_data_associations(
                instance_id,
                data_set_id=data_set_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_application_associations(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListApplicationAssociationsResponse:
        """Returns a paginated list of application associations for an application.

        Args:
            application_id: A unique identifier for the Application.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ThrottlingException | InternalServiceError | RawError``."""
        return unwrap(
            await self._with_raw_response.list_application_associations(
                application_id, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_data_integration_associations(
        self,
        data_integration_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDataIntegrationAssociationsResponse:
        """Returns a paginated list of DataIntegration associations in the account. You cannot create a DataIntegration
        association for a DataIntegration that has been previously associated. Use a different DataIntegration, or
        recreate the DataIntegration using the CreateDataIntegration API.

        Args:
            data_integration_identifier: A unique identifier for the DataIntegration.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ThrottlingException | InternalServiceError | RawError``."""
        return unwrap(
            await self._with_raw_response.list_data_integration_associations(
                data_integration_identifier,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_event_integration_associations(
        self,
        event_integration_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEventIntegrationAssociationsResponse:
        """Returns a paginated list of event integration associations in the account.

        Args:
            event_integration_name: The name of the event integration.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ThrottlingException | InternalServiceError | RawError``."""
        return unwrap(
            await self._with_raw_response.list_event_integration_associations(
                event_integration_name, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def update_data_integration_association(
        self,
        data_integration_identifier: str,
        data_integration_association_identifier: str,
        *,
        body: (
            DataIntegrationsAssociationsRequestUpdateDataIntegrationAssociation
            | DataIntegrationsAssociationsRequestUpdateDataIntegrationAssociationDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates and persists a DataIntegrationAssociation resource. Updating a DataIntegrationAssociation with
        ExecutionConfiguration will rerun the on-demand job.

        Args:
            data_integration_identifier: A unique identifier for the DataIntegration.
            data_integration_association_identifier: A unique identifier. of the DataIntegrationAssociation resource
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServiceError InvalidRequestException ResourceNotFoundException
                ThrottlingException ``error`` is ``AppIntegrationsInvalidRequestException | AccessDeniedException |
                AppIntegrationsResourceNotFoundException | ThrottlingException | InternalServiceError | RawError``."""
        return unwrap(
            await self._with_raw_response.update_data_integration_association(
                data_integration_identifier,
                data_integration_association_identifier,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAssociationWithRawResponse:
        return self._with_raw_response


class AssociationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_analytics_data_set(
        self,
        instance_id: str,
        *,
        body: AnalyticsDataInstanceAssociationRequest | AnalyticsDataInstanceAssociationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateAnalyticsDataSetResponse, AssociateAnalyticsDataSetErrorBody]:
        """Associates the specified dataset for a Connect Customer instance with the target account. You can associate
        only one dataset in a single call.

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
            url_template=self._server.default("/analytics-data/instance/{InstanceId}/association"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AnalyticsDataInstanceAssociationRequest | AnalyticsDataInstanceAssociationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssociateAnalyticsDataSetResponse],
            error_mapper=associate_analytics_data_set_error_mapper,
            request_options=request_options,
        )

    def batch_associate_analytics_data_set(
        self,
        instance_id: str,
        *,
        body: AnalyticsDataInstanceAssociationsRequest | AnalyticsDataInstanceAssociationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchAssociateAnalyticsDataSetResponse, BatchAssociateAnalyticsDataSetErrorBody]:
        """Associates a list of analytics datasets for a given Connect Customer instance to a target account. You can
        associate multiple datasets in a single call.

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
            url_template=self._server.default("/analytics-data/instance/{InstanceId}/associations"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AnalyticsDataInstanceAssociationsRequest | AnalyticsDataInstanceAssociationsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchAssociateAnalyticsDataSetResponse],
            error_mapper=batch_associate_analytics_data_set_error_mapper,
            request_options=request_options,
        )

    def batch_disassociate_analytics_data_set(
        self,
        instance_id: str,
        *,
        body: (
            AnalyticsDataInstanceAssociationsRequestBatchDisassociateAnalyticsDataSet
            | AnalyticsDataInstanceAssociationsRequestBatchDisassociateAnalyticsDataSetDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDisassociateAnalyticsDataSetResponse, BatchDisassociateAnalyticsDataSetErrorBody]:
        """Removes a list of analytics datasets associated with a given Connect Customer instance. You can disassociate
        multiple datasets in a single call.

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
            url_template=self._server.default("/analytics-data/instance/{InstanceId}/associations"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AnalyticsDataInstanceAssociationsRequestBatchDisassociateAnalyticsDataSet
                    | AnalyticsDataInstanceAssociationsRequestBatchDisassociateAnalyticsDataSetDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchDisassociateAnalyticsDataSetResponse],
            error_mapper=batch_disassociate_analytics_data_set_error_mapper,
            request_options=request_options,
        )

    def create_data_integration_association(
        self,
        data_integration_identifier: str,
        *,
        body: DataIntegrationsAssociationsRequest | DataIntegrationsAssociationsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataIntegrationAssociationResponse, CreateDataIntegrationAssociationErrorBody]:
        """Creates and persists a DataIntegrationAssociation resource.

        Args:
            data_integration_identifier: A unique identifier for the DataIntegration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_applications_api(
                "/dataIntegrations/{DataIntegrationIdentifier}/associations"
            ),
            path_params=[param[str]("DataIntegrationIdentifier", data_integration_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataIntegrationsAssociationsRequest | DataIntegrationsAssociationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDataIntegrationAssociationResponse],
            error_mapper=create_data_integration_association_error_mapper,
            request_options=request_options,
        )

    def disassociate_analytics_data_set(
        self,
        instance_id: str,
        *,
        body: (
            AnalyticsDataInstanceAssociationRequestDisassociateAnalyticsDataSet
            | AnalyticsDataInstanceAssociationRequestDisassociateAnalyticsDataSetDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DisassociateAnalyticsDataSetErrorBody]:
        """Removes the dataset ID associated with a given Connect Customer instance.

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
            url_template=self._server.default("/analytics-data/instance/{InstanceId}/association"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AnalyticsDataInstanceAssociationRequestDisassociateAnalyticsDataSet
                    | AnalyticsDataInstanceAssociationRequestDisassociateAnalyticsDataSetDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=disassociate_analytics_data_set_error_mapper,
            request_options=request_options,
        )

    def list_analytics_data_associations(
        self,
        instance_id: str,
        *,
        data_set_id: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAnalyticsDataAssociationsResponse, ListAnalyticsDataAssociationsErrorBody]:
        """Lists the association status of requested dataset ID for a given Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            data_set_id: The identifier of the dataset to get the association status.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/analytics-data/instance/{InstanceId}/association"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[
                param[str | None]("DataSetId", data_set_id),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAnalyticsDataAssociationsResponse],
            error_mapper=list_analytics_data_associations_error_mapper,
            request_options=request_options,
        )

    def list_application_associations(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListApplicationAssociationsResponse, ListApplicationAssociationsErrorBody]:
        """Returns a paginated list of application associations for an application.

        Args:
            application_id: A unique identifier for the Application.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_applications_api(
                "/applications/{ApplicationId}/associations"
            ),
            path_params=[param[str]("ApplicationId", application_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListApplicationAssociationsResponse],
            error_mapper=list_application_associations_error_mapper,
            request_options=request_options,
        )

    def list_data_integration_associations(
        self,
        data_integration_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataIntegrationAssociationsResponse, ListDataIntegrationAssociationsErrorBody]:
        """Returns a paginated list of DataIntegration associations in the account. You cannot create a DataIntegration
        association for a DataIntegration that has been previously associated. Use a different DataIntegration, or
        recreate the DataIntegration using the CreateDataIntegration API.

        Args:
            data_integration_identifier: A unique identifier for the DataIntegration.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_applications_api(
                "/dataIntegrations/{DataIntegrationIdentifier}/associations"
            ),
            path_params=[param[str]("DataIntegrationIdentifier", data_integration_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDataIntegrationAssociationsResponse],
            error_mapper=list_data_integration_associations_error_mapper,
            request_options=request_options,
        )

    def list_event_integration_associations(
        self,
        event_integration_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEventIntegrationAssociationsResponse, ListEventIntegrationAssociationsErrorBody]:
        """Returns a paginated list of event integration associations in the account.

        Args:
            event_integration_name: The name of the event integration.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_applications_api(
                "/eventIntegrations/{EventIntegrationName}/associations"
            ),
            path_params=[param[str]("EventIntegrationName", event_integration_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEventIntegrationAssociationsResponse],
            error_mapper=list_event_integration_associations_error_mapper,
            request_options=request_options,
        )

    def update_data_integration_association(
        self,
        data_integration_identifier: str,
        data_integration_association_identifier: str,
        *,
        body: (
            DataIntegrationsAssociationsRequestUpdateDataIntegrationAssociation
            | DataIntegrationsAssociationsRequestUpdateDataIntegrationAssociationDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateDataIntegrationAssociationErrorBody]:
        """Updates and persists a DataIntegrationAssociation resource. Updating a DataIntegrationAssociation with
        ExecutionConfiguration will rerun the on-demand job.

        Args:
            data_integration_identifier: A unique identifier for the DataIntegration.
            data_integration_association_identifier: A unique identifier. of the DataIntegrationAssociation resource
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_connect_service_applications_api(
                "/dataIntegrations/{DataIntegrationIdentifier}/associations/{DataIntegrationAssociationIdentifier}"
            ),
            path_params=[
                param[str]("DataIntegrationIdentifier", data_integration_identifier),
                param[str]("DataIntegrationAssociationIdentifier", data_integration_association_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DataIntegrationsAssociationsRequestUpdateDataIntegrationAssociation
                    | DataIntegrationsAssociationsRequestUpdateDataIntegrationAssociationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_data_integration_association_error_mapper,
            request_options=request_options,
        )


class AsyncAssociationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_analytics_data_set(
        self,
        instance_id: str,
        *,
        body: AnalyticsDataInstanceAssociationRequest | AnalyticsDataInstanceAssociationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateAnalyticsDataSetResponse, AssociateAnalyticsDataSetErrorBody]:
        """Associates the specified dataset for a Connect Customer instance with the target account. You can associate
        only one dataset in a single call.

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
            url_template=self._server.default("/analytics-data/instance/{InstanceId}/association"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AnalyticsDataInstanceAssociationRequest | AnalyticsDataInstanceAssociationRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssociateAnalyticsDataSetResponse],
            error_mapper=associate_analytics_data_set_error_mapper,
            request_options=request_options,
        )

    async def batch_associate_analytics_data_set(
        self,
        instance_id: str,
        *,
        body: AnalyticsDataInstanceAssociationsRequest | AnalyticsDataInstanceAssociationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchAssociateAnalyticsDataSetResponse, BatchAssociateAnalyticsDataSetErrorBody]:
        """Associates a list of analytics datasets for a given Connect Customer instance to a target account. You can
        associate multiple datasets in a single call.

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
            url_template=self._server.default("/analytics-data/instance/{InstanceId}/associations"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                AnalyticsDataInstanceAssociationsRequest | AnalyticsDataInstanceAssociationsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchAssociateAnalyticsDataSetResponse],
            error_mapper=batch_associate_analytics_data_set_error_mapper,
            request_options=request_options,
        )

    async def batch_disassociate_analytics_data_set(
        self,
        instance_id: str,
        *,
        body: (
            AnalyticsDataInstanceAssociationsRequestBatchDisassociateAnalyticsDataSet
            | AnalyticsDataInstanceAssociationsRequestBatchDisassociateAnalyticsDataSetDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchDisassociateAnalyticsDataSetResponse, BatchDisassociateAnalyticsDataSetErrorBody]:
        """Removes a list of analytics datasets associated with a given Connect Customer instance. You can disassociate
        multiple datasets in a single call.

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
            url_template=self._server.default("/analytics-data/instance/{InstanceId}/associations"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AnalyticsDataInstanceAssociationsRequestBatchDisassociateAnalyticsDataSet
                    | AnalyticsDataInstanceAssociationsRequestBatchDisassociateAnalyticsDataSetDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchDisassociateAnalyticsDataSetResponse],
            error_mapper=batch_disassociate_analytics_data_set_error_mapper,
            request_options=request_options,
        )

    async def create_data_integration_association(
        self,
        data_integration_identifier: str,
        *,
        body: DataIntegrationsAssociationsRequest | DataIntegrationsAssociationsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDataIntegrationAssociationResponse, CreateDataIntegrationAssociationErrorBody]:
        """Creates and persists a DataIntegrationAssociation resource.

        Args:
            data_integration_identifier: A unique identifier for the DataIntegration.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_connect_service_applications_api(
                "/dataIntegrations/{DataIntegrationIdentifier}/associations"
            ),
            path_params=[param[str]("DataIntegrationIdentifier", data_integration_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataIntegrationsAssociationsRequest | DataIntegrationsAssociationsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDataIntegrationAssociationResponse],
            error_mapper=create_data_integration_association_error_mapper,
            request_options=request_options,
        )

    async def disassociate_analytics_data_set(
        self,
        instance_id: str,
        *,
        body: (
            AnalyticsDataInstanceAssociationRequestDisassociateAnalyticsDataSet
            | AnalyticsDataInstanceAssociationRequestDisassociateAnalyticsDataSetDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, DisassociateAnalyticsDataSetErrorBody]:
        """Removes the dataset ID associated with a given Connect Customer instance.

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
            url_template=self._server.default("/analytics-data/instance/{InstanceId}/association"),
            path_params=[param[str]("InstanceId", instance_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    AnalyticsDataInstanceAssociationRequestDisassociateAnalyticsDataSet
                    | AnalyticsDataInstanceAssociationRequestDisassociateAnalyticsDataSetDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=disassociate_analytics_data_set_error_mapper,
            request_options=request_options,
        )

    async def list_analytics_data_associations(
        self,
        instance_id: str,
        *,
        data_set_id: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAnalyticsDataAssociationsResponse, ListAnalyticsDataAssociationsErrorBody]:
        """Lists the association status of requested dataset ID for a given Connect Customer instance.

        Args:
            instance_id: The identifier of the Connect Customer instance. You can find the instance ID in the Amazon
                Resource Name (ARN) of the instance.
            data_set_id: The identifier of the dataset to get the association status.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/analytics-data/instance/{InstanceId}/association"),
            path_params=[param[str]("InstanceId", instance_id)],
            query_params=[
                param[str | None]("DataSetId", data_set_id),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAnalyticsDataAssociationsResponse],
            error_mapper=list_analytics_data_associations_error_mapper,
            request_options=request_options,
        )

    async def list_application_associations(
        self,
        application_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListApplicationAssociationsResponse, ListApplicationAssociationsErrorBody]:
        """Returns a paginated list of application associations for an application.

        Args:
            application_id: A unique identifier for the Application.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_applications_api(
                "/applications/{ApplicationId}/associations"
            ),
            path_params=[param[str]("ApplicationId", application_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListApplicationAssociationsResponse],
            error_mapper=list_application_associations_error_mapper,
            request_options=request_options,
        )

    async def list_data_integration_associations(
        self,
        data_integration_identifier: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDataIntegrationAssociationsResponse, ListDataIntegrationAssociationsErrorBody]:
        """Returns a paginated list of DataIntegration associations in the account. You cannot create a DataIntegration
        association for a DataIntegration that has been previously associated. Use a different DataIntegration, or
        recreate the DataIntegration using the CreateDataIntegration API.

        Args:
            data_integration_identifier: A unique identifier for the DataIntegration.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_applications_api(
                "/dataIntegrations/{DataIntegrationIdentifier}/associations"
            ),
            path_params=[param[str]("DataIntegrationIdentifier", data_integration_identifier)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDataIntegrationAssociationsResponse],
            error_mapper=list_data_integration_associations_error_mapper,
            request_options=request_options,
        )

    async def list_event_integration_associations(
        self,
        event_integration_name: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEventIntegrationAssociationsResponse, ListEventIntegrationAssociationsErrorBody]:
        """Returns a paginated list of event integration associations in the account.

        Args:
            event_integration_name: The name of the event integration.
            next_token: The token for the next set of results. Use the value returned in the previous response in the
                next request to retrieve the next set of results.
            max_results: The maximum number of results to return per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_connect_service_applications_api(
                "/eventIntegrations/{EventIntegrationName}/associations"
            ),
            path_params=[param[str]("EventIntegrationName", event_integration_name)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEventIntegrationAssociationsResponse],
            error_mapper=list_event_integration_associations_error_mapper,
            request_options=request_options,
        )

    async def update_data_integration_association(
        self,
        data_integration_identifier: str,
        data_integration_association_identifier: str,
        *,
        body: (
            DataIntegrationsAssociationsRequestUpdateDataIntegrationAssociation
            | DataIntegrationsAssociationsRequestUpdateDataIntegrationAssociationDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateDataIntegrationAssociationErrorBody]:
        """Updates and persists a DataIntegrationAssociation resource. Updating a DataIntegrationAssociation with
        ExecutionConfiguration will rerun the on-demand job.

        Args:
            data_integration_identifier: A unique identifier for the DataIntegration.
            data_integration_association_identifier: A unique identifier. of the DataIntegrationAssociation resource
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_amazon_connect_service_applications_api(
                "/dataIntegrations/{DataIntegrationIdentifier}/associations/{DataIntegrationAssociationIdentifier}"
            ),
            path_params=[
                param[str]("DataIntegrationIdentifier", data_integration_identifier),
                param[str]("DataIntegrationAssociationIdentifier", data_integration_association_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    DataIntegrationsAssociationsRequestUpdateDataIntegrationAssociation
                    | DataIntegrationsAssociationsRequestUpdateDataIntegrationAssociationDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_data_integration_association_error_mapper,
            request_options=request_options,
        )
