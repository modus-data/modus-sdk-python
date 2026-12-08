# Auto-generated from the Modus API schema. Do not edit by hand.

from __future__ import annotations

from typing import Optional, Protocol, Union

from modus._config import ModusConfig
from modus._generated.models import (
    ApproveAutomationRunStepResponseDto,
    EmailAddressDto,
    ListAutomationRunsResponseDto,
    ListInboundEmailsResponseDto,
    ReportedIssueStreaksResponseDto,
    WorkflowWebhookDto,
    WorkflowWebhookSecretDto,
)
from modus._http import AsyncHttpClient, HttpClient
from modus._openapi_invoke import invoke_operation, invoke_operation_async
from modus._pagination import aip_list_params, build_aip_page_mapped, build_async_aip_page_mapped
from modus._retry import async_with_retry, with_retry
from modus._validation import validate_id, validate_page_size
from modus.management.types import ApproveAutomationRunStep
from modus.types.agents import Agent, AgentType
from modus.types.pagination import AsyncPage, Page
from modus.types.views import VariationView


class _Operations(Protocol):
    @property
    def accept_ownership_transfer(self) -> str: ...

    @property
    def cancel_ownership_transfer(self) -> str: ...

    @property
    def delete(self) -> str: ...

    @property
    def list(self) -> str: ...

    @property
    def restore(self) -> str: ...


class _WorkflowsResourceBase:
    """Generated base for the management ``workflows`` resource."""

    def __init__(self, http: HttpClient, config: ModusConfig, ops: _Operations) -> None:
        self._http = http
        self._config = config
        self._ops = ops

    def list(
        self,
        *,
        page_size: int = 25,
        page_token: Optional[str] = None,
        search: Optional[str] = None,
        type: Optional[AgentType] = None,
        view: Optional[VariationView] = None,
        include_variation: Optional[bool] = None,
    ) -> Page[Agent]:
        """
        List workflows.

        Returns a paginated page of workflows the caller can at least ``use``. Workflows the caller
        cannot see are filtered out. Pagination uses an opaque token returned in
        ``next_page_token``.

        **Requires:** ``workflows:read``

        Args:
            page_size: Items per page. Defaults to 25.
            page_token: Opaque page token from a previous response's ``next_page_token``. Omit for
                the first page.
            search: Case-insensitive substring filter on workflow name.
            type: Filter by workflow type.
            view: Variation view. ``active`` reads the deployed version. ``draft`` reads the latest
                builder snapshot. ``published`` reads only a published workflow of type workflow
                that you can use; tasks are excluded.
            include_variation: Include the requested variation payload (``trigger``,
                ``workflow_structure``, ``agent_selection``) on list rows.

        Returns:
            A page of workflows.

        Example:
            >>> mgmt = modus.management.ModusManagement()
            >>> for wf in mgmt.workflows.list(search="digest").auto_paging_iter():
            ...     print(wf.id, wf.name, wf.status)
        """
        validate_page_size(page_size)
        return self._list_page(page_size, page_token, search, type, view, include_variation)

    def _list_page(
        self,
        page_size: int,
        page_token: Optional[str],
        search: Optional[str],
        type: Optional[AgentType],
        view: Optional[VariationView],
        include_variation: Optional[bool],
    ) -> Page[Agent]:
        params = aip_list_params(page_size, page_token)
        if search is not None:
            params["search"] = search
        if type is not None:
            params["type"] = type
        if view is not None:
            params["view"] = view
        if include_variation is not None:
            params["includeVariation"] = include_variation
        data = with_retry(
            lambda: invoke_operation(
                self._http,
                self._ops.list,
                query=params,
            ),
            self._config.max_retries,
        )
        return build_aip_page_mapped(
            data,
            "workflows",
            Agent.model_validate,
            lambda cur: self._list_page(page_size, cur, search, type, view, include_variation),
        )

    def delete(self, workflow_id: Union[int, str]) -> None:
        """
        Delete a workflow.

        Deletes a workflow and stops its schedule. The workflow can be restored later with POST
        /workflows/{id}/restore. Returns 404 if the workflow does not exist or is already deleted.

        **Requires:** ``workflows:write``

        Args:
            workflow_id: Numeric workflow id.

        Example:
            >>> mgmt = modus.management.ModusManagement()
            >>> mgmt.workflows.delete(workflow_id)
        """
        validate_id(workflow_id, name="workflow_id")
        with_retry(
            lambda: invoke_operation(
                self._http,
                self._ops.delete,
                path_params={"id": workflow_id},
            ),
            self._config.max_retries,
        )

    def restore(self, workflow_id: Union[int, str]) -> Agent:
        """
        Restore a deleted workflow.

        Restores a previously deleted workflow and returns it. The workflow’s schedule is not
        resumed automatically — re-enable it if it should run again. Restoring an active workflow
        returns it unchanged.

        **Requires:** ``workflows:write``

        Args:
            workflow_id: Numeric workflow id.
        """
        validate_id(workflow_id, name="workflow_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                self._ops.restore,
                path_params={"id": workflow_id},
                json_body={},
            ),
            self._config.max_retries,
        )
        return Agent.model_validate(raw)

    def cancel_ownership_transfer(self, workflow_id: Union[int, str]) -> Agent:
        """
        Cancel ownership transfer.

        Cancels a pending ownership transfer. The current owner may cancel; the pending recipient
        may decline.

        **Requires:** ``workflows:write``

        Args:
            workflow_id: Numeric workflow id.
        """
        validate_id(workflow_id, name="workflow_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                self._ops.cancel_ownership_transfer,
                path_params={"id": workflow_id},
            ),
            self._config.max_retries,
        )
        return Agent.model_validate(raw)

    def accept_ownership_transfer(self, workflow_id: Union[int, str]) -> Agent:
        """
        Accept ownership transfer.

        Accepts a pending ownership transfer. Only the pending recipient may invoke this action.

        **Requires:** ``workflows:write``

        Args:
            workflow_id: Numeric workflow id.
        """
        validate_id(workflow_id, name="workflow_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                self._ops.accept_ownership_transfer,
                path_params={"id": workflow_id},
                json_body={},
            ),
            self._config.max_retries,
        )
        return Agent.model_validate(raw)

    def get_email_address(self, workflow_id: Union[int, str]) -> EmailAddressDto:
        """
        Get workflow email address.

        Get the inbound address of a workflow you manage.

        **Requires:** ``workflows:read``

        Args:
            workflow_id: Numeric workflow id.

        Example:
            management.workflows.get_email_address(42)
        """
        validate_id(workflow_id, name="workflow_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "WorkflowEmailAddressController_get",
                path_params={"id": workflow_id},
            ),
            self._config.max_retries,
        )
        return EmailAddressDto.model_validate(raw)

    def rotate_email_address(self, workflow_id: Union[int, str]) -> EmailAddressDto:
        """
        Rotate workflow email address.

        Replace the inbound address of a workflow you manage. The previous address accepts mail for
        seven days.

        **Requires:** ``workflows:write``

        Args:
            workflow_id: Numeric workflow id.

        Example:
            management.workflows.rotate_email_address(42)
        """
        validate_id(workflow_id, name="workflow_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "WorkflowEmailAddressController_rotate",
                path_params={"id": workflow_id},
            ),
            self._config.max_retries,
        )
        return EmailAddressDto.model_validate(raw)

    def disable_email_address(self, workflow_id: Union[int, str]) -> EmailAddressDto:
        """
        Disable workflow email address.

        Disable a workflow email address so incoming mail is dropped.

        **Requires:** ``workflows:write``

        Args:
            workflow_id: Numeric workflow id.

        Example:
            management.workflows.disable_email_address(42)
        """
        validate_id(workflow_id, name="workflow_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "WorkflowEmailAddressController_disable",
                path_params={"id": workflow_id},
            ),
            self._config.max_retries,
        )
        return EmailAddressDto.model_validate(raw)

    def enable_email_address(self, workflow_id: Union[int, str]) -> EmailAddressDto:
        """
        Enable workflow email address.

        Enable the existing address of a deployed email-triggered workflow.

        **Requires:** ``workflows:write``

        Args:
            workflow_id: Numeric workflow id.

        Example:
            management.workflows.enable_email_address(42)
        """
        validate_id(workflow_id, name="workflow_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "WorkflowEmailAddressController_enable",
                path_params={"id": workflow_id},
            ),
            self._config.max_retries,
        )
        return EmailAddressDto.model_validate(raw)

    def revoke_previous_email_address(self, workflow_id: Union[int, str]) -> EmailAddressDto:
        """
        Revoke previous workflow email address.

        Stop accepting mail at the previous address before its grace period ends.

        **Requires:** ``workflows:write``

        Args:
            workflow_id: Numeric workflow id.

        Example:
            management.workflows.revoke_previous_email_address(42)
        """
        validate_id(workflow_id, name="workflow_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "WorkflowEmailAddressController_revokePrevious",
                path_params={"id": workflow_id},
            ),
            self._config.max_retries,
        )
        return EmailAddressDto.model_validate(raw)

    def list_inbound_emails(
        self,
        workflow_id: Union[int, str],
        *,
        page_token: Optional[str] = None,
        page_size: Optional[int] = None,
    ) -> ListInboundEmailsResponseDto:
        """
        List the emails a workflow's email trigger received.

        Newest first, with what became of each email. Requires manage permission on the workflow:
        returns 403 if you can only use it, and 404 if you cannot access it.

        **Requires:** ``workflows:read``

        Args:
            workflow_id: Numeric workflow id.
            page_token: Opaque page token from a previous response's ``next_page_token``. Omit for
                the first page.
            page_size: Max emails per page. Defaults to 10.

        Example:
            >>> mgmt.workflows.list_inbound_emails(42)
        """
        validate_id(workflow_id, name="workflow_id")
        query: dict = {}
        if page_token is not None:
            query["pageToken"] = page_token
        if page_size is not None:
            query["pageSize"] = page_size
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "WorkflowInboundEmailsController_list",
                path_params={"id": workflow_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return ListInboundEmailsResponseDto.model_validate(raw)

    def approve_run_step(
        self,
        workflow_id: Union[int, str],
        run_id: str,
        step_id: str,
        input: ApproveAutomationRunStep,
    ) -> ApproveAutomationRunStepResponseDto:
        """
        Approve a pending workflow step.

        Sends the chosen option for a workflow run step that is waiting for a person. A step
        assigned to a person needs a person: a service account token gets 403. Returns 404 when the
        caller cannot use the workflow. A step assigned to someone else is refused unless the caller
        can manage that workflow.

        **Requires:** ``workflows:write``

        Args:
            workflow_id: Numeric workflow id.
            run_id: Workflow run identifier.
            step_id: Workflow node id awaiting approval.
            input: Request body; see :class:`ApproveAutomationRunStep`.

        Example:
            >>> from modus._generated.models import ApproveAutomationRunStepDto

        Example:
            >>> mgmt.workflows.approve_run_step(42, "RUN_ID", "STEP_ID", ApproveAutomationRunStepDto.model_validate({"optionId": "approve"}))
        """
        validate_id(workflow_id, name="workflow_id")
        validate_id(run_id, name="run_id")
        validate_id(step_id, name="step_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "WorkflowRunsController_approveStep",
                path_params={"id": workflow_id, "runId": run_id, "stepId": step_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ApproveAutomationRunStepResponseDto.model_validate(raw)

    def list_all_runs(
        self,
        *,
        status: Optional[str] = None,
        timeframe: Optional[str] = None,
        approval_scope: Optional[str] = None,
        search: Optional[str] = None,
        page_size: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> ListAutomationRunsResponseDto:
        """
        List recent runs across the workflows the caller may use.

        Returns run history across workflows the caller may use. Supports status, timeframe,
        approval scope, search and pagination filters. Inaccessible workflows contribute no runs or
        counts.

        **Requires:** ``workflows:read``

        Args:
            status: Filter by run status (running / awaiting_human / completed / error / cancelled /
                all_executions).
            timeframe: Filter by run timeframe (e.g. last_hour / last_day / last_week).
            approval_scope: Approval scope filter (mine / all). Only meaningful with
                ``status=awaiting_human``.
            search: Case-insensitive substring filter on the parent workflow name.
            page_size: Max items per page. Defaults to 25. Must be between 1 and 100.
            page_token: Opaque page token from a previous response's ``next_page_token``. Omit for
                the first page.

        Example:
            >>> mgmt.workflows.list_all_runs()
        """
        query: dict = {}
        if status is not None:
            query["status"] = status
        if timeframe is not None:
            query["timeframe"] = timeframe
        if approval_scope is not None:
            query["approvalScope"] = approval_scope
        if search is not None:
            query["search"] = search
        if page_size is not None:
            query["pageSize"] = page_size
        if page_token is not None:
            query["pageToken"] = page_token
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "AllRunsController_listAll",
                query=query,
            ),
            self._config.max_retries,
        )
        return ListAutomationRunsResponseDto.model_validate(raw)

    def list_reported_issue_streaks(self) -> ReportedIssueStreaksResponseDto:
        """
        List workflows whose last 3 runs reported an issue.

        Returns the ids of the workflows the caller may use whose last 3 finished runs all completed
        with an issue reported by one of their steps. Only workflows with such a run in the last 30
        days are checked, at most 25.

        **Requires:** ``workflows:read``

        Example:
            >>> mgmt.workflows.list_reported_issue_streaks()
        """
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "AllRunsController_listReportedIssueStreaks",
            ),
            self._config.max_retries,
        )
        return ReportedIssueStreaksResponseDto.model_validate(raw)

    def get_webhook(self, workflow_id: Union[int, str]) -> WorkflowWebhookDto:
        """
        Get workflow webhook.

        Get webhook configuration for a workflow you manage. The secret is never returned by this
        operation.

        **Requires:** ``workflows:read``

        Args:
            workflow_id: Numeric workflow id.

        Example:
            management.workflows.get_webhook(42)
        """
        validate_id(workflow_id, name="workflow_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "WorkflowWebhookController_get",
                path_params={"id": workflow_id},
            ),
            self._config.max_retries,
        )
        return WorkflowWebhookDto.model_validate(raw)

    def rotate_webhook(self, workflow_id: Union[int, str]) -> WorkflowWebhookSecretDto:
        """
        Rotate workflow webhook secret.

        Generate a webhook secret for a workflow you manage, immediately invalidating any previous
        secret. Save the returned secret; it is shown only once.

        **Requires:** ``workflows:write``

        Args:
            workflow_id: Numeric workflow id.

        Example:
            management.workflows.rotate_webhook(42)
        """
        validate_id(workflow_id, name="workflow_id")
        raw = with_retry(
            lambda: invoke_operation(
                self._http,
                "WorkflowWebhookController_rotate",
                path_params={"id": workflow_id},
            ),
            self._config.max_retries,
        )
        return WorkflowWebhookSecretDto.model_validate(raw)

    def revoke_webhook(self, workflow_id: Union[int, str]) -> None:
        """
        Revoke workflow webhook.

        Revoke the webhook secret for a workflow you manage. New requests are rejected until a new
        secret is generated.

        **Requires:** ``workflows:write``

        Args:
            workflow_id: Numeric workflow id.

        Returns:
            Webhook secret revoked.

        Example:
            management.workflows.revoke_webhook(42)
        """
        validate_id(workflow_id, name="workflow_id")
        with_retry(
            lambda: invoke_operation(
                self._http,
                "WorkflowWebhookController_revoke",
                path_params={"id": workflow_id},
            ),
            self._config.max_retries,
        )


class _AsyncWorkflowsResourceBase:
    """Generated base for the management ``workflows`` resource."""

    def __init__(self, http: AsyncHttpClient, config: ModusConfig, ops: _Operations) -> None:
        self._http = http
        self._config = config
        self._ops = ops

    async def list(
        self,
        *,
        page_size: int = 25,
        page_token: Optional[str] = None,
        search: Optional[str] = None,
        type: Optional[AgentType] = None,
        view: Optional[VariationView] = None,
        include_variation: Optional[bool] = None,
    ) -> AsyncPage[Agent]:
        """
        List workflows.

        Returns a paginated page of workflows the caller can at least ``use``. Workflows the caller
        cannot see are filtered out. Pagination uses an opaque token returned in
        ``next_page_token``.

        **Requires:** ``workflows:read``

        Args:
            page_size: Items per page. Defaults to 25.
            page_token: Opaque page token from a previous response's ``next_page_token``. Omit for
                the first page.
            search: Case-insensitive substring filter on workflow name.
            type: Filter by workflow type.
            view: Variation view. ``active`` reads the deployed version. ``draft`` reads the latest
                builder snapshot. ``published`` reads only a published workflow of type workflow
                that you can use; tasks are excluded.
            include_variation: Include the requested variation payload (``trigger``,
                ``workflow_structure``, ``agent_selection``) on list rows.

        Returns:
            A page of workflows.
        """
        validate_page_size(page_size)
        return await self._list_page(page_size, page_token, search, type, view, include_variation)

    async def _list_page(
        self,
        page_size: int,
        page_token: Optional[str],
        search: Optional[str],
        type: Optional[AgentType],
        view: Optional[VariationView],
        include_variation: Optional[bool],
    ) -> AsyncPage[Agent]:
        params = aip_list_params(page_size, page_token)
        if search is not None:
            params["search"] = search
        if type is not None:
            params["type"] = type
        if view is not None:
            params["view"] = view
        if include_variation is not None:
            params["includeVariation"] = include_variation
        data = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                self._ops.list,
                query=params,
            ),
            self._config.max_retries,
        )
        return build_async_aip_page_mapped(
            data,
            "workflows",
            Agent.model_validate,
            lambda cur: self._list_page(page_size, cur, search, type, view, include_variation),
        )

    async def delete(self, workflow_id: Union[int, str]) -> None:
        """
        Delete a workflow.

        Deletes a workflow and stops its schedule. The workflow can be restored later with POST
        /workflows/{id}/restore. Returns 404 if the workflow does not exist or is already deleted.

        **Requires:** ``workflows:write``

        Args:
            workflow_id: Numeric workflow id.
        """
        validate_id(workflow_id, name="workflow_id")
        await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                self._ops.delete,
                path_params={"id": workflow_id},
            ),
            self._config.max_retries,
        )

    async def restore(self, workflow_id: Union[int, str]) -> Agent:
        """
        Restore a deleted workflow.

        Restores a previously deleted workflow and returns it. The workflow’s schedule is not
        resumed automatically — re-enable it if it should run again. Restoring an active workflow
        returns it unchanged.

        **Requires:** ``workflows:write``

        Args:
            workflow_id: Numeric workflow id.
        """
        validate_id(workflow_id, name="workflow_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                self._ops.restore,
                path_params={"id": workflow_id},
                json_body={},
            ),
            self._config.max_retries,
        )
        return Agent.model_validate(raw)

    async def cancel_ownership_transfer(self, workflow_id: Union[int, str]) -> Agent:
        """
        Cancel ownership transfer.

        Cancels a pending ownership transfer. The current owner may cancel; the pending recipient
        may decline.

        **Requires:** ``workflows:write``

        Args:
            workflow_id: Numeric workflow id.
        """
        validate_id(workflow_id, name="workflow_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                self._ops.cancel_ownership_transfer,
                path_params={"id": workflow_id},
            ),
            self._config.max_retries,
        )
        return Agent.model_validate(raw)

    async def accept_ownership_transfer(self, workflow_id: Union[int, str]) -> Agent:
        """
        Accept ownership transfer.

        Accepts a pending ownership transfer. Only the pending recipient may invoke this action.

        **Requires:** ``workflows:write``

        Args:
            workflow_id: Numeric workflow id.
        """
        validate_id(workflow_id, name="workflow_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                self._ops.accept_ownership_transfer,
                path_params={"id": workflow_id},
                json_body={},
            ),
            self._config.max_retries,
        )
        return Agent.model_validate(raw)

    async def get_email_address(self, workflow_id: Union[int, str]) -> EmailAddressDto:
        """
        Get workflow email address.

        Get the inbound address of a workflow you manage.

        **Requires:** ``workflows:read``

        Args:
            workflow_id: Numeric workflow id.
        """
        validate_id(workflow_id, name="workflow_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "WorkflowEmailAddressController_get",
                path_params={"id": workflow_id},
            ),
            self._config.max_retries,
        )
        return EmailAddressDto.model_validate(raw)

    async def rotate_email_address(self, workflow_id: Union[int, str]) -> EmailAddressDto:
        """
        Rotate workflow email address.

        Replace the inbound address of a workflow you manage. The previous address accepts mail for
        seven days.

        **Requires:** ``workflows:write``

        Args:
            workflow_id: Numeric workflow id.
        """
        validate_id(workflow_id, name="workflow_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "WorkflowEmailAddressController_rotate",
                path_params={"id": workflow_id},
            ),
            self._config.max_retries,
        )
        return EmailAddressDto.model_validate(raw)

    async def disable_email_address(self, workflow_id: Union[int, str]) -> EmailAddressDto:
        """
        Disable workflow email address.

        Disable a workflow email address so incoming mail is dropped.

        **Requires:** ``workflows:write``

        Args:
            workflow_id: Numeric workflow id.
        """
        validate_id(workflow_id, name="workflow_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "WorkflowEmailAddressController_disable",
                path_params={"id": workflow_id},
            ),
            self._config.max_retries,
        )
        return EmailAddressDto.model_validate(raw)

    async def enable_email_address(self, workflow_id: Union[int, str]) -> EmailAddressDto:
        """
        Enable workflow email address.

        Enable the existing address of a deployed email-triggered workflow.

        **Requires:** ``workflows:write``

        Args:
            workflow_id: Numeric workflow id.
        """
        validate_id(workflow_id, name="workflow_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "WorkflowEmailAddressController_enable",
                path_params={"id": workflow_id},
            ),
            self._config.max_retries,
        )
        return EmailAddressDto.model_validate(raw)

    async def revoke_previous_email_address(self, workflow_id: Union[int, str]) -> EmailAddressDto:
        """
        Revoke previous workflow email address.

        Stop accepting mail at the previous address before its grace period ends.

        **Requires:** ``workflows:write``

        Args:
            workflow_id: Numeric workflow id.
        """
        validate_id(workflow_id, name="workflow_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "WorkflowEmailAddressController_revokePrevious",
                path_params={"id": workflow_id},
            ),
            self._config.max_retries,
        )
        return EmailAddressDto.model_validate(raw)

    async def list_inbound_emails(
        self,
        workflow_id: Union[int, str],
        *,
        page_token: Optional[str] = None,
        page_size: Optional[int] = None,
    ) -> ListInboundEmailsResponseDto:
        """
        List the emails a workflow's email trigger received.

        Newest first, with what became of each email. Requires manage permission on the workflow:
        returns 403 if you can only use it, and 404 if you cannot access it.

        **Requires:** ``workflows:read``

        Args:
            workflow_id: Numeric workflow id.
            page_token: Opaque page token from a previous response's ``next_page_token``. Omit for
                the first page.
            page_size: Max emails per page. Defaults to 10.
        """
        validate_id(workflow_id, name="workflow_id")
        query: dict = {}
        if page_token is not None:
            query["pageToken"] = page_token
        if page_size is not None:
            query["pageSize"] = page_size
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "WorkflowInboundEmailsController_list",
                path_params={"id": workflow_id},
                query=query,
            ),
            self._config.max_retries,
        )
        return ListInboundEmailsResponseDto.model_validate(raw)

    async def approve_run_step(
        self,
        workflow_id: Union[int, str],
        run_id: str,
        step_id: str,
        input: ApproveAutomationRunStep,
    ) -> ApproveAutomationRunStepResponseDto:
        """
        Approve a pending workflow step.

        Sends the chosen option for a workflow run step that is waiting for a person. A step
        assigned to a person needs a person: a service account token gets 403. Returns 404 when the
        caller cannot use the workflow. A step assigned to someone else is refused unless the caller
        can manage that workflow.

        **Requires:** ``workflows:write``

        Args:
            workflow_id: Numeric workflow id.
            run_id: Workflow run identifier.
            step_id: Workflow node id awaiting approval.
            input: Request body; see :class:`ApproveAutomationRunStep`.
        """
        validate_id(workflow_id, name="workflow_id")
        validate_id(run_id, name="run_id")
        validate_id(step_id, name="step_id")
        body = input.model_dump(mode="json", by_alias=True, exclude_none=True)
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "WorkflowRunsController_approveStep",
                path_params={"id": workflow_id, "runId": run_id, "stepId": step_id},
                json_body=body,
            ),
            self._config.max_retries,
        )
        return ApproveAutomationRunStepResponseDto.model_validate(raw)

    async def list_all_runs(
        self,
        *,
        status: Optional[str] = None,
        timeframe: Optional[str] = None,
        approval_scope: Optional[str] = None,
        search: Optional[str] = None,
        page_size: Optional[int] = None,
        page_token: Optional[str] = None,
    ) -> ListAutomationRunsResponseDto:
        """
        List recent runs across the workflows the caller may use.

        Returns run history across workflows the caller may use. Supports status, timeframe,
        approval scope, search and pagination filters. Inaccessible workflows contribute no runs or
        counts.

        **Requires:** ``workflows:read``

        Args:
            status: Filter by run status (running / awaiting_human / completed / error / cancelled /
                all_executions).
            timeframe: Filter by run timeframe (e.g. last_hour / last_day / last_week).
            approval_scope: Approval scope filter (mine / all). Only meaningful with
                ``status=awaiting_human``.
            search: Case-insensitive substring filter on the parent workflow name.
            page_size: Max items per page. Defaults to 25. Must be between 1 and 100.
            page_token: Opaque page token from a previous response's ``next_page_token``. Omit for
                the first page.
        """
        query: dict = {}
        if status is not None:
            query["status"] = status
        if timeframe is not None:
            query["timeframe"] = timeframe
        if approval_scope is not None:
            query["approvalScope"] = approval_scope
        if search is not None:
            query["search"] = search
        if page_size is not None:
            query["pageSize"] = page_size
        if page_token is not None:
            query["pageToken"] = page_token
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "AllRunsController_listAll",
                query=query,
            ),
            self._config.max_retries,
        )
        return ListAutomationRunsResponseDto.model_validate(raw)

    async def list_reported_issue_streaks(self) -> ReportedIssueStreaksResponseDto:
        """
        List workflows whose last 3 runs reported an issue.

        Returns the ids of the workflows the caller may use whose last 3 finished runs all completed
        with an issue reported by one of their steps. Only workflows with such a run in the last 30
        days are checked, at most 25.

        **Requires:** ``workflows:read``
        """
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "AllRunsController_listReportedIssueStreaks",
            ),
            self._config.max_retries,
        )
        return ReportedIssueStreaksResponseDto.model_validate(raw)

    async def get_webhook(self, workflow_id: Union[int, str]) -> WorkflowWebhookDto:
        """
        Get workflow webhook.

        Get webhook configuration for a workflow you manage. The secret is never returned by this
        operation.

        **Requires:** ``workflows:read``

        Args:
            workflow_id: Numeric workflow id.
        """
        validate_id(workflow_id, name="workflow_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "WorkflowWebhookController_get",
                path_params={"id": workflow_id},
            ),
            self._config.max_retries,
        )
        return WorkflowWebhookDto.model_validate(raw)

    async def rotate_webhook(self, workflow_id: Union[int, str]) -> WorkflowWebhookSecretDto:
        """
        Rotate workflow webhook secret.

        Generate a webhook secret for a workflow you manage, immediately invalidating any previous
        secret. Save the returned secret; it is shown only once.

        **Requires:** ``workflows:write``

        Args:
            workflow_id: Numeric workflow id.
        """
        validate_id(workflow_id, name="workflow_id")
        raw = await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "WorkflowWebhookController_rotate",
                path_params={"id": workflow_id},
            ),
            self._config.max_retries,
        )
        return WorkflowWebhookSecretDto.model_validate(raw)

    async def revoke_webhook(self, workflow_id: Union[int, str]) -> None:
        """
        Revoke workflow webhook.

        Revoke the webhook secret for a workflow you manage. New requests are rejected until a new
        secret is generated.

        **Requires:** ``workflows:write``

        Args:
            workflow_id: Numeric workflow id.

        Returns:
            Webhook secret revoked.
        """
        validate_id(workflow_id, name="workflow_id")
        await async_with_retry(
            lambda: invoke_operation_async(
                self._http,
                "WorkflowWebhookController_revoke",
                path_params={"id": workflow_id},
            ),
            self._config.max_retries,
        )
