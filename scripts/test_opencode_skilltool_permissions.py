#!/usr/bin/env python3
"""Exercise OpenCode's native SkillTool through a deterministic local mock provider.

This is a host tool/permission integration test, not model inference or Level C.
All provider traffic is loopback-only; no external model/API is contacted.
"""
from __future__ import annotations

import base64
import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
SKILL_ID = "agent-operating-protocol"
EXPECTED_BODY_MARKER = f"# Skill: {SKILL_ID}"
USERNAME = "opencode"
PASSWORD = "skilltool-b2-local-test"
WAIT_SECONDS = 40


class ProviderState:
    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.requests: list[dict] = []
        self.errors: list[str] = []

    def reset(self) -> None:
        with self.lock:
            self.requests.clear()
            self.errors.clear()

    def record(self, payload: dict) -> int:
        with self.lock:
            self.requests.append(payload)
            return len(self.requests)


class MockProviderHandler(BaseHTTPRequestHandler):
    state: ProviderState

    def log_message(self, _format: str, *_args: object) -> None:
        return

    def do_GET(self) -> None:
        if self.path.rstrip("/") == "/v1/models":
            body = json.dumps({
                "object": "list",
                "data": [{"id": "mock-model", "object": "model", "created": 0, "owned_by": "local"}],
            }).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        self.send_error(404)

    def do_POST(self) -> None:
        if not self.path.endswith("/chat/completions"):
            self.send_error(404)
            return
        try:
            size = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(size))
            if not isinstance(payload, dict):
                raise ValueError("request body is not a JSON object")
        except Exception as error:
            self.state.errors.append(f"invalid provider request: {error}")
            self.send_error(400)
            return

        call_number = self.state.record(payload)
        if call_number == 1:
            tools = payload.get("tools") or []
            has_skill_tool = any(
                (item.get("function") or {}).get("name") == "skill" or item.get("name") == "skill"
                for item in tools if isinstance(item, dict)
            )
            if not has_skill_tool:
                self.state.errors.append("native 'skill' tool was not present in the provider tool catalogue")
            response = {
                "id": "chatcmpl-skilltool-b2",
                "object": "chat.completion",
                "created": 1,
                "model": "mock-model",
                "choices": [{
                    "index": 0,
                    "message": {
                        "role": "assistant",
                        "content": None,
                        "tool_calls": [{
                            "id": "call_skilltool_b2",
                            "type": "function",
                            "function": {
                                "name": "skill",
                                "arguments": json.dumps({"id": SKILL_ID}),
                            },
                        }],
                    },
                    "finish_reason": "tool_calls",
                }],
                "usage": {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2},
            }
        else:
            response = {
                "id": "chatcmpl-skilltool-b2-final",
                "object": "chat.completion",
                "created": 2,
                "model": "mock-model",
                "choices": [{
                    "index": 0,
                    "message": {"role": "assistant", "content": "Deterministic host test completed."},
                    "finish_reason": "stop",
                }],
                "usage": {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2},
            }
        self._send_completion(response, stream=bool(payload.get("stream")))

    def _send_completion(self, response: dict, stream: bool) -> None:
        if not stream:
            body = json.dumps(response).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Connection", "close")
            self.end_headers()
            self.wfile.write(body)
            self.close_connection = True
            return

        choice = response["choices"][0]
        if choice["finish_reason"] == "tool_calls":
            chunks = [
                {"id": response["id"], "object": "chat.completion.chunk", "created": response["created"],
                 "model": response["model"], "choices": [{"index": 0, "delta": {"role": "assistant"}, "finish_reason": None}]},
                {"id": response["id"], "object": "chat.completion.chunk", "created": response["created"],
                 "model": response["model"], "choices": [{"index": 0, "delta": {"tool_calls": [{
                     "index": 0, "id": "call_skilltool_b2", "type": "function",
                     "function": {"name": "skill", "arguments": json.dumps({"id": SKILL_ID})},
                 }]}, "finish_reason": None}]},
                {"id": response["id"], "object": "chat.completion.chunk", "created": response["created"],
                 "model": response["model"], "choices": [{"index": 0, "delta": {}, "finish_reason": "tool_calls"}]},
            ]
        else:
            chunks = [
                {"id": response["id"], "object": "chat.completion.chunk", "created": response["created"],
                 "model": response["model"], "choices": [{"index": 0, "delta": {"role": "assistant", "content": "Deterministic host test completed."}, "finish_reason": None}]},
                {"id": response["id"], "object": "chat.completion.chunk", "created": response["created"],
                 "model": response["model"], "choices": [{"index": 0, "delta": {}, "finish_reason": "stop"}]},
            ]
        body = "".join("data: " + json.dumps(chunk) + "\n\n" for chunk in chunks) + "data: [DONE]\n\n"
        encoded = body.encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.send_header("Cache-Control", "no-cache")
        self.send_header("Connection", "close")
        self.send_header("Content-Length", str(len(encoded)))
        self.end_headers()
        self.wfile.write(encoded)
        self.wfile.flush()
        self.close_connection = True


def free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def api_request(base_url: str, method: str, path: str, body: dict | None = None) -> tuple[int, bytes]:
    headers = {"Authorization": "Basic " + base64.b64encode(f"{USERNAME}:{PASSWORD}".encode()).decode()}
    data = None
    if body is not None:
        data = json.dumps(body).encode()
        headers["Content-Type"] = "application/json"
    request = Request(base_url + path, data=data, headers=headers, method=method)
    try:
        with urlopen(request, timeout=45) as response:
            return response.status, response.read()
    except HTTPError as error:
        return error.code, error.read()
    except URLError as error:
        raise RuntimeError(f"OpenCode API request failed for {path}: {error}") from error


def tool_messages(requests: list[dict]) -> list[str]:
    found: list[str] = []
    for request in requests:
        for message in request.get("messages", []):
            if isinstance(message, dict) and message.get("role") in {"tool", "function"}:
                found.append(json.dumps(message.get("content"), ensure_ascii=False))
    return found


def run_case(
    *,
    label: str,
    rules: list[dict],
    base_url: str,
    project: Path,
    provider: ProviderState,
) -> None:
    provider.reset()
    status, payload = api_request(base_url, "POST", "/api/session", {
        "title": f"SkillTool permission test — {label}",
        "location": {"directory": str(project)},
        "permissions": rules,
    })
    if status != 200:
        raise RuntimeError(f"{label}: session.create returned HTTP {status}: {payload[:1200]!r}")
    session = json.loads(payload)["data"]
    session_id = session["id"]

    status, payload = api_request(base_url, "POST", f"/api/session/{session_id}/prompt", {
        "text": f"Load the skill with ID {SKILL_ID}. Do not perform any other task.",
    })
    if status not in {200, 202}:
        raise RuntimeError(f"{label}: session.prompt returned HTTP {status}: {payload[:1200]!r}")

    status, payload = api_request(base_url, "POST", f"/api/experimental/session/{session_id}/wait", {})
    if status not in {200, 204}:
        raise RuntimeError(f"{label}: session.wait returned HTTP {status}: {payload[:1200]!r}")

    deadline = time.time() + 10
    while time.time() < deadline:
        with provider.lock:
            count = len(provider.requests)
        if count >= 2:
            break
        time.sleep(0.2)

    with provider.lock:
        captured = list(provider.requests)
        errors = list(provider.errors)
    if errors:
        raise RuntimeError(f"{label}: mock provider errors: {errors}")
    if len(captured) < 2:
        raise RuntimeError(f"{label}: expected tool call and follow-up provider request; captured {len(captured)}")

    messages = tool_messages(captured)
    combined = "\n".join(messages)
    loaded = EXPECTED_BODY_MARKER in combined
    permission_error = "Permission denied" in combined or f"Unable to load skill {SKILL_ID}" in combined

    # Capture the host's public session transcript as a second independent observation.
    msg_status, msg_payload = api_request(
        base_url, "GET", f"/api/session/{session_id}/message?order=asc&limit=200"
    )
    transcript = ""
    if msg_status == 200:
        transcript = json.dumps(json.loads(msg_payload), ensure_ascii=False)

    if label == "allow":
        if not loaded:
            raise RuntimeError(
                "allow case did not deliver the native SkillTool body to the provider; "
                f"tool_messages={combined[:2500]!r}; transcript={transcript[:2500]!r}; "
                f"provider_requests={[(item.get('model'), [m.get('role') for m in item.get('messages', [])], [((t.get('function') or {}).get('name')) for t in item.get('tools', []) if isinstance(t, dict)]) for item in captured]!r}"
            )
        print(f"PASS: native SkillTool invocation loaded {SKILL_ID} when the session permission allowed it")
    elif label == "deny":
        if loaded:
            raise RuntimeError("deny case leaked the protected Skill body despite an explicit skill deny")
        if not permission_error and "Permission denied" not in transcript and "Unable to load skill" not in transcript:
            raise RuntimeError(
                "deny case did not expose a permission-denied/tool-failure outcome; "
                f"tool_messages={combined[:2500]!r}; transcript={transcript[:2500]!r}"
            )
        print(f"PASS: native SkillTool invocation denied {SKILL_ID} and did not expose its body")
    else:
        raise RuntimeError(f"unknown test case: {label}")


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: test_opencode_skilltool_permissions.py /path/to/opencode", file=sys.stderr)
        return 2
    opencode = Path(sys.argv[1]).resolve()
    if not opencode.is_file():
        print(f"OpenCode binary not found: {opencode}", file=sys.stderr)
        return 2

    version = subprocess.run([str(opencode), "--version"], check=True, capture_output=True, text=True).stdout.strip()
    if "2.6.7" not in version:
        print(f"expected OpenCode v2.6.7, got {version!r}", file=sys.stderr)
        return 1

    state = ProviderState()
    handler = type("BoundMockProviderHandler", (MockProviderHandler,), {"state": state})
    provider_server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    provider_port = provider_server.server_address[1]
    provider_thread = threading.Thread(target=provider_server.serve_forever, daemon=True)
    provider_thread.start()

    with tempfile.TemporaryDirectory(prefix="telar-skilltool-b2-") as temp:
        temp_root = Path(temp)
        project = temp_root / "project"
        shutil.copytree(ROOT / "skills", project / "skills")
        config_dir = temp_root / "config"
        config_dir.mkdir()
        config = {
            "$schema": "https://opencode.ai/config.json",
            "model": "local/mock",
            "default_agent": "build",
            "skills": ["./skills"],
            "providers": {
                "local": {
                    "name": "Telar local deterministic mock",
                    "package": "@opencode/ai/providers/openai-compatible",
                    "settings": {
                        "baseURL": f"http://127.0.0.1:{provider_port}/v1",
                        "apiKey": "loopback-only-test-key",
                    },
                    "models": {
                        "mock": {
                            "name": "Deterministic SkillTool test",
                            "modelID": "mock-model",
                            "limit": {"context": 131072, "output": 4096},
                            "capabilities": {"tools": True, "input": ["text"], "output": ["text"]},
                        }
                    },
                }
            },
        }
        (project / "opencode.jsonc").write_text(json.dumps(config, indent=2), encoding="utf-8")

        env = os.environ.copy()
        env.update({
            "OPENCODE_CONFIG_DIR": str(config_dir),
            "OPENCODE_SERVER_USERNAME": USERNAME,
            "OPENCODE_SERVER_PASSWORD": PASSWORD,
            "OPENCODE_DISABLE_MODELS_FETCH": "true",
            "OPENCODE_DISABLE_AUTOUPDATE": "true",
        })
        server_port = free_port()
        base_url = f"http://127.0.0.1:{server_port}"
        log_path = temp_root / "opencode-server.log"
        with log_path.open("w", encoding="utf-8") as log:
            process = subprocess.Popen(
                [str(opencode), "serve", "--hostname", "127.0.0.1", "--port", str(server_port)],
                cwd=project, env=env, stdout=log, stderr=subprocess.STDOUT,
            )
            try:
                ready = False
                for _ in range(60):
                    if process.poll() is not None:
                        raise RuntimeError(f"OpenCode server exited early; log: {log_path.read_text(errors='replace')[-6000:]}")
                    try:
                        status, payload = api_request(
                            base_url, "GET", f"/api/skill?location%5Bdirectory%5D={project}"
                        )
                    except RuntimeError as error:
                        status, payload = 0, str(error).encode()
                    if status == 200:
                        ready = True
                        break
                    time.sleep(1)
                if not ready:
                    log_excerpt = log_path.read_text(encoding="utf-8", errors="replace")[-8000:]
                    raise RuntimeError(
                        f"OpenCode server did not become ready; last HTTP {status}: {payload[:1000]!r}; "
                        f"server log:\\n{log_excerpt}"
                    )

                allow_rules = [{"action": "skill", "resource": "*", "effect": "allow"}]
                deny_rules = [
                    {"action": "skill", "resource": "*", "effect": "allow"},
                    {"action": "skill", "resource": SKILL_ID, "effect": "deny"},
                ]
                run_case(label="allow", rules=allow_rules, base_url=base_url, project=project, provider=state)
                run_case(label="deny", rules=deny_rules, base_url=base_url, project=project, provider=state)
            finally:
                process.terminate()
                try:
                    process.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait(timeout=5)

    provider_server.shutdown()
    provider_server.server_close()
    print("PASS: native SkillTool permission allow/deny checks completed using a loopback mock provider")
    print("LIMITATION: this validates host tool invocation and permission enforcement only; it is not model routing or instruction-following evidence.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as error:
        print(f"FAIL: {error}", file=sys.stderr)
        raise SystemExit(1)
