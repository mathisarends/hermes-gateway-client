# DO NOT EDIT. Generated from Hermes 5db6268e3ecb67fc1ff5a0d9be905228612ec519
# Contract SHA-256: 958d300a402aa050a1b44769ce2e9828a18ce1b1c4414692a24c16de31164608
from hermes_gateway_client.models import PingParams, PingResult
from hermes_gateway_client.rpc import Invoke, RpcNamespace

from .domains.a2a import A2aAPI
from .domains.agents import AgentsAPI
from .domains.approval import ApprovalAPI
from .domains.billing import BillingAPI
from .domains.bot_delivery import BotDeliveryAPI
from .domains.bot_relay import BotRelayAPI
from .domains.browser import BrowserAPI
from .domains.clarify import ClarifyAPI
from .domains.cli import CliAPI
from .domains.client import ClientAPI
from .domains.clipboard import ClipboardAPI
from .domains.command import CommandAPI
from .domains.commands import CommandsAPI
from .domains.complete import CompleteAPI
from .domains.config import ConfigAPI
from .domains.connection import ConnectionAPI
from .domains.connectors import ConnectorsAPI
from .domains.cron import CronAPI
from .domains.delegation import DelegationAPI
from .domains.diagnostics import DiagnosticsAPI
from .domains.display import DisplayAPI
from .domains.file import FileAPI
from .domains.free_tier import FreeTierAPI
from .domains.gateway import GatewayAPI
from .domains.groups import GroupsAPI
from .domains.handoff import HandoffAPI
from .domains.i18n import I18nAPI
from .domains.image import ImageAPI
from .domains.input import InputAPI
from .domains.insights import InsightsAPI
from .domains.kanban import KanbanAPI
from .domains.learning import LearningAPI
from .domains.llm import LlmAPI
from .domains.machine import MachineAPI
from .domains.mcp import McpAPI
from .domains.message import MessageAPI
from .domains.model import ModelAPI
from .domains.onboarding import OnboardingAPI
from .domains.paste import PasteAPI
from .domains.pdf import PdfAPI
from .domains.pet import PetAPI
from .domains.plugins import PluginsAPI
from .domains.preview import PreviewAPI
from .domains.process import ProcessAPI
from .domains.profiles import ProfilesAPI
from .domains.project import ProjectAPI
from .domains.projects import ProjectsAPI
from .domains.prompt import PromptAPI
from .domains.reload import ReloadAPI
from .domains.request import RequestAPI
from .domains.rollback import RollbackAPI
from .domains.runtime import RuntimeAPI
from .domains.session import SessionAPI
from .domains.setup import SetupAPI
from .domains.shared_metrics import SharedMetricsAPI
from .domains.shell import ShellAPI
from .domains.skills import SkillsAPI
from .domains.slash import SlashAPI
from .domains.spawn_tree import SpawnTreeAPI
from .domains.subagent import SubagentAPI
from .domains.subscription import SubscriptionAPI
from .domains.system import SystemAPI
from .domains.terminal import TerminalAPI
from .domains.tools import ToolsAPI
from .domains.toolsets import ToolsetsAPI
from .domains.usage import UsageAPI
from .domains.vault import VaultAPI
from .domains.verification import VerificationAPI
from .domains.voice import VoiceAPI
from .domains.wake import WakeAPI
from .domains.worker import WorkerAPI


class GatewayFacade(RpcNamespace):
    def __init__(self, invoke: Invoke) -> None:
        super().__init__(invoke)
        self.a2a = A2aAPI(invoke)
        self.agents = AgentsAPI(invoke)
        self.approval = ApprovalAPI(invoke)
        self.billing = BillingAPI(invoke)
        self.bot_delivery = BotDeliveryAPI(invoke)
        self.bot_relay = BotRelayAPI(invoke)
        self.browser = BrowserAPI(invoke)
        self.clarify = ClarifyAPI(invoke)
        self.cli = CliAPI(invoke)
        self.client = ClientAPI(invoke)
        self.clipboard = ClipboardAPI(invoke)
        self.command = CommandAPI(invoke)
        self.commands = CommandsAPI(invoke)
        self.complete = CompleteAPI(invoke)
        self.config = ConfigAPI(invoke)
        self.connection = ConnectionAPI(invoke)
        self.connectors = ConnectorsAPI(invoke)
        self.cron = CronAPI(invoke)
        self.delegation = DelegationAPI(invoke)
        self.diagnostics = DiagnosticsAPI(invoke)
        self.display = DisplayAPI(invoke)
        self.file = FileAPI(invoke)
        self.free_tier = FreeTierAPI(invoke)
        self.gateway = GatewayAPI(invoke)
        self.groups = GroupsAPI(invoke)
        self.handoff = HandoffAPI(invoke)
        self.i18n = I18nAPI(invoke)
        self.image = ImageAPI(invoke)
        self.input = InputAPI(invoke)
        self.insights = InsightsAPI(invoke)
        self.kanban = KanbanAPI(invoke)
        self.learning = LearningAPI(invoke)
        self.llm = LlmAPI(invoke)
        self.machine = MachineAPI(invoke)
        self.mcp = McpAPI(invoke)
        self.message = MessageAPI(invoke)
        self.model = ModelAPI(invoke)
        self.onboarding = OnboardingAPI(invoke)
        self.paste = PasteAPI(invoke)
        self.pdf = PdfAPI(invoke)
        self.pet = PetAPI(invoke)
        self.plugins = PluginsAPI(invoke)
        self.preview = PreviewAPI(invoke)
        self.process = ProcessAPI(invoke)
        self.profiles = ProfilesAPI(invoke)
        self.project = ProjectAPI(invoke)
        self.projects = ProjectsAPI(invoke)
        self.prompt = PromptAPI(invoke)
        self.reload = ReloadAPI(invoke)
        self.request = RequestAPI(invoke)
        self.rollback = RollbackAPI(invoke)
        self.runtime = RuntimeAPI(invoke)
        self.session = SessionAPI(invoke)
        self.setup = SetupAPI(invoke)
        self.shared_metrics = SharedMetricsAPI(invoke)
        self.shell = ShellAPI(invoke)
        self.skills = SkillsAPI(invoke)
        self.slash = SlashAPI(invoke)
        self.spawn_tree = SpawnTreeAPI(invoke)
        self.subagent = SubagentAPI(invoke)
        self.subscription = SubscriptionAPI(invoke)
        self.system = SystemAPI(invoke)
        self.terminal = TerminalAPI(invoke)
        self.tools = ToolsAPI(invoke)
        self.toolsets = ToolsetsAPI(invoke)
        self.usage = UsageAPI(invoke)
        self.vault = VaultAPI(invoke)
        self.verification = VerificationAPI(invoke)
        self.voice = VoiceAPI(invoke)
        self.wake = WakeAPI(invoke)
        self.worker = WorkerAPI(invoke)

    async def ping(
        self, params: PingParams | None = None, *, timeout: float = 30
    ) -> PingResult:
        """Cheapest liveness probe; answered on the WS reader thread even while
        every agent is mid-turn."""
        return await self._call("ping", params, PingResult, timeout=timeout)
