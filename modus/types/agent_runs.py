"""Agent automation run types — re-exported from OpenAPI DTOs."""

from __future__ import annotations

from .._generated.models import (
    ActiveConversationRunDto,
    ActiveRunsBySessionDto,
    ActiveRunsBySessionResponseDto,
    ActiveRunsResponseDto,
    AgentRunDto,
    AutomationRunListItemDto,
    BrowserDraftRunDto,
    CancelRunDto,
    CopilotRunDto,
    DashboardAssistantRunDto,
    DashboardCopilotRunDto,
    EditQueuedRunDto,
    FollowUpRunDto,
    GetAutomationRunResponseDto,
    InterruptRunDto,
    ListAutomationRunsResponseDto,
    ModusRunDto,
    ResumeRunDto,
    RunAdmissionResponseDto,
    RunEnvelopeDto,
    RunEventsPollEventDto,
    RunEventsPollResponseDto,
    RunEventsPollStatus,
    SkillRunDto,
    WorkflowActionDto,
)

AgentRunListItem = AutomationRunListItemDto
AgentRun = GetAutomationRunResponseDto
AgentRunListPage = ListAutomationRunsResponseDto
ActiveConversationRun = ActiveConversationRunDto
ActiveConversationRunListPage = ActiveRunsResponseDto
ActiveRunsBySessionRequest = ActiveRunsBySessionDto
ActiveRunsBySessionResponse = ActiveRunsBySessionResponseDto
AgentRunCreateRequest = AgentRunDto
SkillRunCreateRequest = SkillRunDto
ModusRunCreateRequest = ModusRunDto
ContextSuggestionRunCreateRequest = RunEnvelopeDto
ResumeRunRequest = ResumeRunDto
WorkflowCopilotRunCreateRequest = CopilotRunDto
BrowserDraftRunCreateRequest = BrowserDraftRunDto
DashboardAssistantRunCreateRequest = DashboardAssistantRunDto
DashboardCopilotRunCreateRequest = DashboardCopilotRunDto
CancelRunRequest = CancelRunDto
InterruptRunRequest = InterruptRunDto
EditQueuedRunRequest = EditQueuedRunDto
FollowUpRunRequest = FollowUpRunDto
RunAdmission = RunAdmissionResponseDto
RunEventsPoll = RunEventsPollResponseDto
RunEventsPollEvent = RunEventsPollEventDto
WorkflowActionRequest = WorkflowActionDto

__all__ = [
    "ActiveConversationRun",
    "ActiveConversationRunDto",
    "ActiveConversationRunListPage",
    "ActiveRunsBySessionDto",
    "ActiveRunsBySessionRequest",
    "ActiveRunsBySessionResponse",
    "ActiveRunsBySessionResponseDto",
    "ActiveRunsResponseDto",
    "AgentRun",
    "AgentRunCreateRequest",
    "AgentRunListItem",
    "AgentRunListPage",
    "BrowserDraftRunCreateRequest",
    "WorkflowCopilotRunCreateRequest",
    "DashboardAssistantRunCreateRequest",
    "DashboardCopilotRunCreateRequest",
    "CancelRunRequest",
    "EditQueuedRunRequest",
    "FollowUpRunRequest",
    "InterruptRunRequest",
    "ModusRunCreateRequest",
    "ContextSuggestionRunCreateRequest",
    "ResumeRunRequest",
    "RunAdmission",
    "RunEventsPoll",
    "RunEventsPollEvent",
    "RunEventsPollEventDto",
    "RunEventsPollResponseDto",
    "RunEventsPollStatus",
    "SkillRunCreateRequest",
    "WorkflowActionRequest",
    "AgentRunDto",
    "AutomationRunListItemDto",
    "CancelRunDto",
    "EditQueuedRunDto",
    "FollowUpRunDto",
    "GetAutomationRunResponseDto",
    "InterruptRunDto",
    "ListAutomationRunsResponseDto",
    "ModusRunDto",
    "ResumeRunDto",
    "RunAdmissionResponseDto",
    "SkillRunDto",
    "WorkflowActionDto",
]
