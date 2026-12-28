"""Kelvia's agent directory, simulated on your computer.

Run it in its own terminal and leave it open: uv run mock_api.py
You don't need to change this file.
"""

import json
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = 8000
SLOW_SECONDS = 4
SLOW_AGENTS = {"AGT-06", "AGT-13", "AGT-18"}

NAMES = [
    "Ana Ruiz", "Ben Okafor", "Carla Mendes", "David Kim", "Elena Popova",
    "Farid Haddad", "Greta Lind", "Hugo Torres", "Irene Costa", "Jonas Weber",
    "Karima Said", "Leo Martin", "Maya Singh", "Nico Ferrari", "Olga Novak",
    "Pablo Vidal", "Quinn Murphy", "Rosa Almeida", "Samir Aziz", "Tessa Bakker",
]
TEAMS = ["Deliveries", "Returns", "Billing", "Technical"]

AGENTS = {}
for number, agent_name in enumerate(NAMES, start=1):
    agent_id = f"AGT-{number:02d}"
    AGENTS[agent_id] = {
        "agent_id": agent_id,
        "name": agent_name,
        "team": TEAMS[number % 4],
    }


def waiting_time(agent_id):
    """Return the seconds the server takes. Always the same for each agent."""
    if agent_id in SLOW_AGENTS:
        return SLOW_SECONDS
    return 0.2 + int(agent_id[4:]) % 4 / 10


class DirectoryHandler(BaseHTTPRequestHandler):
    """Answer the requests of the agent directory."""

    def do_GET(self):  # noqa: N802
        """Return one agent as JSON, after its waiting time."""
        agent = AGENTS.get(self.path.removeprefix("/agents/"))
        if agent is None:
            self.answer(404, {"error": "Agent not found"})
            return
        time.sleep(waiting_time(agent["agent_id"]))
        self.answer(200, agent)

    def answer(self, status, data):
        """Send a JSON answer."""
        try:
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(data).encode())
        except ConnectionError:
            pass  # The client stopped waiting before the answer was ready

    def log_message(self, format, *args):
        """Keep the terminal quiet."""


if __name__ == "__main__":
    print(f"Agent directory ready at http://127.0.0.1:{PORT}/agents/AGT-01")
    print("Press Ctrl+C to stop it")
    try:
        ThreadingHTTPServer(("127.0.0.1", PORT), DirectoryHandler).serve_forever()
    except KeyboardInterrupt:
        print("Stopped")
