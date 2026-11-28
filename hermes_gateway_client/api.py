# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from enum import StrEnum

from hermes_gateway_client.domains import (
    A2aApi,
    AgentsApi,
    ApprovalApi,
    BillingApi,
    BotDeliveryApi,
    BotRelayApi,
    BrowserApi,
    ClarifyApi,
    CliApi,
    ClientApi,
    ClipboardApi,
    CommandApi,
    CommandsApi,
    CompleteApi,
    ConfigApi,
    ConnectionApi,
    ConnectorsApi,
    CronApi,
    DelegationApi,
    DiagnosticsApi,
    DisplayApi,
    FileApi,
    FreeTierApi,
    GatewayApi,
    GroupsApi,
    HandoffApi,
    I18nApi,
    ImageApi,
    InputApi,
    InsightsApi,
    KanbanApi,
    LearningApi,
    LlmApi,
    MachineApi,
    McpApi,
    MessageApi,
    ModelApi,
    OnboardingApi,
    PasteApi,
    PdfApi,
    PetApi,
    PluginsApi,
    PreviewApi,
    ProcessApi,
    ProfilesApi,
    ProjectApi,
    ProjectsApi,
    PromptApi,
    ReloadApi,
    RequestApi,
    RollbackApi,
    RuntimeApi,
    SessionApi,
    SetupApi,
    SharedMetricsApi,
    ShellApi,
    SkillsApi,
    SlashApi,
    SpawnTreeApi,
    SubagentApi,
    SubscriptionApi,
    SystemApi,
    TerminalApi,
    ToolsApi,
    ToolsetsApi,
    UsageApi,
    VaultApi,
    VerificationApi,
    VoiceApi,
    WakeApi,
    WorkerApi,
)
from hermes_gateway_client.models import PingParams, PingResult
from hermes_gateway_client.rpc import RpcExecutor, decode_result


class RootCommand(StrEnum):
    PING = "ping"


class GatewayFacade:
    def __init__(self, executor: RpcExecutor) -> None:
        self._executor = executor
        self.a2a = A2aApi(executor)
        self.agents = AgentsApi(executor)
        self.approval = ApprovalApi(executor)
        self.billing = BillingApi(executor)
        self.bot_delivery = BotDeliveryApi(executor)
        self.bot_relay = BotRelayApi(executor)
        self.browser = BrowserApi(executor)
        self.clarify = ClarifyApi(executor)
        self.cli = CliApi(executor)
        self.client = ClientApi(executor)
        self.clipboard = ClipboardApi(executor)
        self.command = CommandApi(executor)
        self.commands = CommandsApi(executor)
        self.complete = CompleteApi(executor)
        self.config = ConfigApi(executor)
        self.connection = ConnectionApi(executor)
        self.connectors = ConnectorsApi(executor)
        self.cron = CronApi(executor)
        self.delegation = DelegationApi(executor)
        self.diagnostics = DiagnosticsApi(executor)
        self.display = DisplayApi(executor)
        self.file = FileApi(executor)
        self.free_tier = FreeTierApi(executor)
        self.gateway = GatewayApi(executor)
        self.groups = GroupsApi(executor)
        self.handoff = HandoffApi(executor)
        self.i18n = I18nApi(executor)
        self.image = ImageApi(executor)
        self.input = InputApi(executor)
        self.insights = InsightsApi(executor)
        self.kanban = KanbanApi(executor)
        self.learning = LearningApi(executor)
        self.llm = LlmApi(executor)
        self.machine = MachineApi(executor)
        self.mcp = McpApi(executor)
        self.message = MessageApi(executor)
        self.model = ModelApi(executor)
        self.onboarding = OnboardingApi(executor)
        self.paste = PasteApi(executor)
        self.pdf = PdfApi(executor)
        self.pet = PetApi(executor)
        self.plugins = PluginsApi(executor)
        self.preview = PreviewApi(executor)
        self.process = ProcessApi(executor)
        self.profiles = ProfilesApi(executor)
        self.project = ProjectApi(executor)
        self.projects = ProjectsApi(executor)
        self.prompt = PromptApi(executor)
        self.reload = ReloadApi(executor)
        self.request = RequestApi(executor)
        self.rollback = RollbackApi(executor)
        self.runtime = RuntimeApi(executor)
        self.session = SessionApi(executor)
        self.setup = SetupApi(executor)
        self.shared_metrics = SharedMetricsApi(executor)
        self.shell = ShellApi(executor)
        self.skills = SkillsApi(executor)
        self.slash = SlashApi(executor)
        self.spawn_tree = SpawnTreeApi(executor)
        self.subagent = SubagentApi(executor)
        self.subscription = SubscriptionApi(executor)
        self.system = SystemApi(executor)
        self.terminal = TerminalApi(executor)
        self.tools = ToolsApi(executor)
        self.toolsets = ToolsetsApi(executor)
        self.usage = UsageApi(executor)
        self.vault = VaultApi(executor)
        self.verification = VerificationApi(executor)
        self.voice = VoiceApi(executor)
        self.wake = WakeApi(executor)
        self.worker = WorkerApi(executor)

    async def ping(self, *, timeout: float = 30) -> PingResult:
        """Cheapest liveness probe; answered on the WS reader thread even while
        every agent is mid-turn."""
        params = PingParams()
        rpc_reply = await self._executor.execute(
            method=RootCommand.PING, params=params, timeout=timeout
        )
        return decode_result(PingResult, rpc_reply)
