from api.client import NexoraClient
from PySide6.QtCore import Slot
from services.workers.base_worker import BaseWorker


class CommandsWorker(BaseWorker):
    def __init__(self, client: NexoraClient, agent_id: int):
        super().__init__()
        self.client = client
        self.agent_id = agent_id

    @Slot()
    def get_agent_commands(self, params: dict = None):
        if params is None:
            params = {}
        self._run_async(self.client.commands.get_commands, self.agent_id, params)

    @Slot()
    def create_agent_command(self, command_type: str, payload: dict = None):
        if payload is None:
            payload = {}
        self._run_async(
            self.client.commands.create_command, self.agent_id, command_type, payload
        )
