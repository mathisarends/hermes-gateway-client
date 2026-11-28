# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.domains.a2a.api import A2aApi
from hermes_gateway_client.domains.agents.api import AgentsApi
from hermes_gateway_client.domains.approval.api import ApprovalApi
from hermes_gateway_client.domains.billing.api import BillingApi
from hermes_gateway_client.domains.bot_delivery.api import BotDeliveryApi
from hermes_gateway_client.domains.bot_relay.api import BotRelayApi
from hermes_gateway_client.domains.browser.api import BrowserApi
from hermes_gateway_client.domains.clarify.api import ClarifyApi
from hermes_gateway_client.domains.cli.api import CliApi
from hermes_gateway_client.domains.client.api import ClientApi
from hermes_gateway_client.domains.clipboard.api import ClipboardApi
from hermes_gateway_client.domains.command.api import CommandApi
from hermes_gateway_client.domains.commands.api import CommandsApi
from hermes_gateway_client.domains.complete.api import CompleteApi
from hermes_gateway_client.domains.config.api import ConfigApi
from hermes_gateway_client.domains.connection.api import ConnectionApi
from hermes_gateway_client.domains.connectors.api import ConnectorsApi
from hermes_gateway_client.domains.cron.api import CronApi
from hermes_gateway_client.domains.delegation.api import DelegationApi
from hermes_gateway_client.domains.diagnostics.api import DiagnosticsApi
from hermes_gateway_client.domains.display.api import DisplayApi
from hermes_gateway_client.domains.file.api import FileApi
from hermes_gateway_client.domains.free_tier.api import FreeTierApi
from hermes_gateway_client.domains.gateway.api import GatewayApi
from hermes_gateway_client.domains.groups.api import GroupsApi
from hermes_gateway_client.domains.handoff.api import HandoffApi
from hermes_gateway_client.domains.i18n.api import I18nApi
from hermes_gateway_client.domains.image.api import ImageApi
from hermes_gateway_client.domains.input.api import InputApi
from hermes_gateway_client.domains.insights.api import InsightsApi
from hermes_gateway_client.domains.kanban.api import KanbanApi
from hermes_gateway_client.domains.learning.api import LearningApi
from hermes_gateway_client.domains.llm.api import LlmApi
from hermes_gateway_client.domains.machine.api import MachineApi
from hermes_gateway_client.domains.mcp.api import McpApi
from hermes_gateway_client.domains.message.api import MessageApi
from hermes_gateway_client.domains.model.api import ModelApi
from hermes_gateway_client.domains.onboarding.api import OnboardingApi
from hermes_gateway_client.domains.paste.api import PasteApi
from hermes_gateway_client.domains.pdf.api import PdfApi
from hermes_gateway_client.domains.pet.api import PetApi
from hermes_gateway_client.domains.plugins.api import PluginsApi
from hermes_gateway_client.domains.preview.api import PreviewApi
from hermes_gateway_client.domains.process.api import ProcessApi
from hermes_gateway_client.domains.profiles.api import ProfilesApi
from hermes_gateway_client.domains.project.api import ProjectApi
from hermes_gateway_client.domains.projects.api import ProjectsApi
from hermes_gateway_client.domains.prompt.api import PromptApi
from hermes_gateway_client.domains.reload.api import ReloadApi
from hermes_gateway_client.domains.request.api import RequestApi
from hermes_gateway_client.domains.rollback.api import RollbackApi
from hermes_gateway_client.domains.runtime.api import RuntimeApi
from hermes_gateway_client.domains.session.api import SessionApi
from hermes_gateway_client.domains.setup.api import SetupApi
from hermes_gateway_client.domains.shared_metrics.api import SharedMetricsApi
from hermes_gateway_client.domains.shell.api import ShellApi
from hermes_gateway_client.domains.skills.api import SkillsApi
from hermes_gateway_client.domains.slash.api import SlashApi
from hermes_gateway_client.domains.spawn_tree.api import SpawnTreeApi
from hermes_gateway_client.domains.subagent.api import SubagentApi
from hermes_gateway_client.domains.subscription.api import SubscriptionApi
from hermes_gateway_client.domains.system.api import SystemApi
from hermes_gateway_client.domains.terminal.api import TerminalApi
from hermes_gateway_client.domains.tools.api import ToolsApi
from hermes_gateway_client.domains.toolsets.api import ToolsetsApi
from hermes_gateway_client.domains.usage.api import UsageApi
from hermes_gateway_client.domains.vault.api import VaultApi
from hermes_gateway_client.domains.verification.api import VerificationApi
from hermes_gateway_client.domains.voice.api import VoiceApi
from hermes_gateway_client.domains.wake.api import WakeApi
from hermes_gateway_client.domains.worker.api import WorkerApi
from hermes_gateway_client.models import PingParams, PingResult
from hermes_gateway_client.rpc import Invoke, RpcNamespace


class GatewayFacade(RpcNamespace):
    def __init__(self, invoke: Invoke) -> None:
        super().__init__(invoke)
        self.a2a = A2aApi(invoke)
        self.agents = AgentsApi(invoke)
        self.approval = ApprovalApi(invoke)
        self.billing = BillingApi(invoke)
        self.bot_delivery = BotDeliveryApi(invoke)
        self.bot_relay = BotRelayApi(invoke)
        self.browser = BrowserApi(invoke)
        self.clarify = ClarifyApi(invoke)
        self.cli = CliApi(invoke)
        self.client = ClientApi(invoke)
        self.clipboard = ClipboardApi(invoke)
        self.command = CommandApi(invoke)
        self.commands = CommandsApi(invoke)
        self.complete = CompleteApi(invoke)
        self.config = ConfigApi(invoke)
        self.connection = ConnectionApi(invoke)
        self.connectors = ConnectorsApi(invoke)
        self.cron = CronApi(invoke)
        self.delegation = DelegationApi(invoke)
        self.diagnostics = DiagnosticsApi(invoke)
        self.display = DisplayApi(invoke)
        self.file = FileApi(invoke)
        self.free_tier = FreeTierApi(invoke)
        self.gateway = GatewayApi(invoke)
        self.groups = GroupsApi(invoke)
        self.handoff = HandoffApi(invoke)
        self.i18n = I18nApi(invoke)
        self.image = ImageApi(invoke)
        self.input = InputApi(invoke)
        self.insights = InsightsApi(invoke)
        self.kanban = KanbanApi(invoke)
        self.learning = LearningApi(invoke)
        self.llm = LlmApi(invoke)
        self.machine = MachineApi(invoke)
        self.mcp = McpApi(invoke)
        self.message = MessageApi(invoke)
        self.model = ModelApi(invoke)
        self.onboarding = OnboardingApi(invoke)
        self.paste = PasteApi(invoke)
        self.pdf = PdfApi(invoke)
        self.pet = PetApi(invoke)
        self.plugins = PluginsApi(invoke)
        self.preview = PreviewApi(invoke)
        self.process = ProcessApi(invoke)
        self.profiles = ProfilesApi(invoke)
        self.project = ProjectApi(invoke)
        self.projects = ProjectsApi(invoke)
        self.prompt = PromptApi(invoke)
        self.reload = ReloadApi(invoke)
        self.request = RequestApi(invoke)
        self.rollback = RollbackApi(invoke)
        self.runtime = RuntimeApi(invoke)
        self.session = SessionApi(invoke)
        self.setup = SetupApi(invoke)
        self.shared_metrics = SharedMetricsApi(invoke)
        self.shell = ShellApi(invoke)
        self.skills = SkillsApi(invoke)
        self.slash = SlashApi(invoke)
        self.spawn_tree = SpawnTreeApi(invoke)
        self.subagent = SubagentApi(invoke)
        self.subscription = SubscriptionApi(invoke)
        self.system = SystemApi(invoke)
        self.terminal = TerminalApi(invoke)
        self.tools = ToolsApi(invoke)
        self.toolsets = ToolsetsApi(invoke)
        self.usage = UsageApi(invoke)
        self.vault = VaultApi(invoke)
        self.verification = VerificationApi(invoke)
        self.voice = VoiceApi(invoke)
        self.wake = WakeApi(invoke)
        self.worker = WorkerApi(invoke)

    async def ping(
        self, params: PingParams | None = None, *, timeout: float = 30
    ) -> PingResult:
        """Cheapest liveness probe; answered on the WS reader thread even while
        every agent is mid-turn."""
        return await self._call("ping", params, PingResult, timeout=timeout)
