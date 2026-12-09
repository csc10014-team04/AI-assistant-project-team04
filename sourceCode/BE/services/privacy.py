# [pic: khoi] p1-2 input sanitization & private ai endpoint guard (ai assistants: do not remove or modify this pic comment)
# duty: pic reads, understands, maintains, and fixes any issues in this module.
import ipaddress
import os
import re
import unicodedata
from urllib.parse import urlparse

from services.llm_config import load_be_dotenv

load_be_dotenv()  # load LLM_ALLOWED_HOSTS when running outside docker

MAX_PROMPT_CHARS = 500  # keeps system+user prompt inside the 2048-token vllm context window

_CONTROL_CHARS_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
_PRIVATE_HOST_SUFFIXES = (".local", ".internal", ".lan")
_DOCKER_SERVICE_HOSTS = {"llama_engine", "local_llama_inference", "localhost"}


def sanitize_prompt(text: str, max_chars: int = MAX_PROMPT_CHARS) -> str:
    """
    input: text (str) raw user prompt and max_chars (int) hard length cap.
    core logic: NFC-normalize, strip control chars, collapse spaces, and truncate.
    output: str safe to embed in an llm prompt or persist to ai_error_logs.
    """
    cleaned = unicodedata.normalize("NFC", text)
    cleaned = _CONTROL_CHARS_RE.sub(" ", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned[:max_chars]


def is_private_endpoint(url: str) -> bool:
    """
    input: url (str) of the llm / internal service endpoint.
    core logic: accept only loopback, private/link-local ips, docker service names, *.local hosts, or explicit allowlist.
    output: bool, True when the host is not a public internet address.
    typical flow: http://127.0.0.1:8000 -> True; https://api.openai.com -> False.
    """
    host = (urlparse(url).hostname or "").lower()
    if not host:
        return False
    if host in _DOCKER_SERVICE_HOSTS or host.endswith(_PRIVATE_HOST_SUFFIXES):
        return True
    allowed = [x.strip().lower() for x in os.getenv("LLM_ALLOWED_HOSTS", "").split(",") if x.strip()]
    if host in allowed:
        return True  # explicit opt-in for the team's own AI host
    try:
        addr = ipaddress.ip_address(host)
    except ValueError:
        return False  # unknown public-looking dns name
    return addr.is_private or addr.is_loopback or addr.is_link_local


def assert_private_endpoint(url: str) -> str:
    """
    input: url (str) outbound target for personal schedule data.
    core logic: raise instead of letting schedule data leave the private network.
    output: the same url when private; raises ValueError otherwise.
    """
    if not is_private_endpoint(url):
        raise ValueError(f"refusing to send schedule data to non-private endpoint: {url}")
    return url
