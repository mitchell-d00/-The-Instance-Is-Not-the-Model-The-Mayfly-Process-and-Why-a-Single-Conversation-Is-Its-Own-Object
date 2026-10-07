"""
Provider adapters for Study 0.

Each adapter exposes a single method:

    complete(prompt: str, max_tokens: int) -> str

and a `label` describing the exact model version, which is recorded in
every result row. A run without a version label is not reproducible and
the harness will refuse it.

The `mock` adapter runs offline with configurable nondeterminism so the
harness can be verified without spending money. Verify with mock first.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import random
import urllib.error
import urllib.request


class AdapterError(RuntimeError):
    pass


class BaseAdapter:
    label = "unlabeled"

    def complete(self, prompt: str, max_tokens: int = 256) -> str:
        raise NotImplementedError


class MockAdapter(BaseAdapter):
    """Offline adapter with a tunable divergence rate.

    Generates a deterministic base response from a hash of the prompt, then
    perturbs a token with probability `divergence_rate`. This imitates the
    behaviour Study 0 is built to measure: a nominally deterministic endpoint
    that is reproducible only most of the time.

    Use it to confirm the harness recovers a known floor. If you set
    --mock-divergence 0.05 and the analysis reports roughly 0.95 exact-match,
    the harness works.
    """

    def __init__(self, divergence_rate: float = 0.05, seed: int | None = None):
        if not math.isfinite(divergence_rate) or not 0 <= divergence_rate <= 1:
            raise AdapterError("mock divergence must be finite and between 0 and 1")
        self.divergence_rate = divergence_rate
        self.label = f"mock/deterministic-sim-d{divergence_rate}"
        self._rng = random.Random(seed)

    def complete(self, prompt: str, max_tokens: int = 256) -> str:
        h = hashlib.sha256(prompt.encode()).hexdigest()
        words = [h[i:i + 5] for i in range(0, 60, 5)]
        if self._rng.random() < self.divergence_rate:
            idx = self._rng.randrange(len(words))
            words[idx] = f"{self._rng.randrange(16**5):05x}"
        return " ".join(words)


class HTTPJSONAdapter(BaseAdapter):
    """Minimal JSON-over-HTTP adapter, stdlib only.

    Subclasses supply the URL, headers, request body, and a function to pull
    text out of the response. Kept deliberately small: Study 0 issues the same
    single-turn request many times and needs nothing else.
    """

    url = ""
    api_key_env = ""

    def __init__(self, model: str, timeout: int = 60):
        self.model = model
        self.label = f"{self.__class__.__name__}:{model}"
        self.timeout = timeout
        self.api_key = os.environ.get(self.api_key_env, "")
        if not self.api_key:
            raise AdapterError(
                f"Set {self.api_key_env} in your environment before running."
            )

    def headers(self) -> dict:
        raise NotImplementedError

    def body(self, prompt: str, max_tokens: int) -> dict:
        raise NotImplementedError

    def extract(self, payload: dict) -> str:
        raise NotImplementedError

    def complete(self, prompt: str, max_tokens: int = 256) -> str:
        data = json.dumps(self.body(prompt, max_tokens)).encode()
        req = urllib.request.Request(
            self.url, data=data, headers=self.headers(), method="POST"
        )
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                payload = json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            raise AdapterError(f"HTTP {e.code}: {e.read().decode()[:400]}")
        except urllib.error.URLError as e:
            raise AdapterError(f"network error: {e}") from e
        except (OSError, ValueError) as e:
            raise AdapterError(f"invalid response or transport failure: {type(e).__name__}") from e
        try:
            text = self.extract(payload)
            if not isinstance(text, str) or not text.strip():
                raise ValueError("no nonempty text output")
            return text
        except (KeyError, IndexError, TypeError, ValueError, AttributeError) as e:
            raise AdapterError(f"unusable provider response: {type(e).__name__}") from e


class AnthropicAdapter(HTTPJSONAdapter):
    url = "https://api.anthropic.com/v1/messages"
    api_key_env = "ANTHROPIC_API_KEY"

    def headers(self):
        return {
            "content-type": "application/json",
            "x-api-key": self.api_key,
            "anthropic-version": "2023-06-01",
        }

    def body(self, prompt, max_tokens):
        return {
            "model": self.model,
            "max_tokens": max_tokens,
            "temperature": 0,
            "messages": [{"role": "user", "content": prompt}],
        }

    def extract(self, payload):
        return "".join(
            b.get("text", "") for b in payload.get("content", [])
            if b.get("type") == "text"
        )


class OpenAICompatAdapter(HTTPJSONAdapter):
    """Works with any endpoint exposing the OpenAI chat-completions shape.

    Override `url` via OPENAI_BASE_URL to point at a local server (vLLM,
    llama.cpp, Ollama's compat endpoint). The locally hosted, fixed-batch
    condition described in protocol §5.2 step 5 is the one that should
    approach exact reproducibility. Residual divergence needs separate
    diagnosis of the controller and serving stack; this adapter cannot
    determine its cause.
    """

    api_key_env = "OPENAI_API_KEY"

    def __init__(self, model: str, timeout: int = 60):
        base = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1")
        self.url = base.rstrip("/") + "/chat/completions"
        super().__init__(model, timeout)

    def headers(self):
        return {
            "content-type": "application/json",
            "authorization": f"Bearer {self.api_key}",
        }

    def body(self, prompt, max_tokens):
        b = {
            "model": self.model,
            "max_tokens": max_tokens,
            "temperature": 0,
            "messages": [{"role": "user", "content": prompt}],
        }
        seed = os.environ.get("OPENAI_SEED")
        if seed:
            b["seed"] = int(seed)
        return b

    def extract(self, payload):
        return payload["choices"][0]["message"]["content"]


def build(name: str, model: str | None, **kw) -> BaseAdapter:
    name = name.lower()
    if name == "mock":
        return MockAdapter(
            divergence_rate=kw.get("mock_divergence", 0.05),
            seed=kw.get("seed"),
        )
    if not model or not model.strip():
        raise AdapterError(f"--model is required for adapter '{name}'")
    if name == "anthropic":
        return AnthropicAdapter(model)
    if name == "local" and not os.environ.get("OPENAI_BASE_URL"):
        raise AdapterError("local requires an explicit OPENAI_BASE_URL; refusing the hosted default")
    if name in ("openai", "openai-compat", "local"):
        return OpenAICompatAdapter(model)
    raise AdapterError(f"unknown adapter '{name}'")
