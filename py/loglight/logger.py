from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from typing import Any, Dict, Optional


LEVELS = {"debug": 10, "info": 20, "warn": 30, "error": 40}


def _ts() -> str:
    return datetime.now(timezone.utc).isoformat()


class Logger:
    def __init__(self, level: str = "info", stream = sys.stdout, redact_keys: Optional[list[str]] = None) -> None:
        self.level = level
        self.stream = stream
        self.redact_keys = set(redact_keys or [])

    def _emit(self, level: str, msg: str, ctx: Optional[Dict[str, Any]] = None) -> None:
        if LEVELS[level] < LEVELS.get(self.level, 20):
            return
        payload = {"level": level, "ts": _ts(), "msg": msg}
        if ctx:
            payload["ctx"] = {k: ("[REDACTED]" if k in self.redact_keys else v) for k, v in ctx.items()}
        self.stream.write(json.dumps(payload) + "\n")
        self.stream.flush()

    def debug(self, msg: str, ctx: Optional[Dict[str, Any]] = None) -> None:
        self._emit("debug", msg, ctx)

    def info(self, msg: str, ctx: Optional[Dict[str, Any]] = None) -> None:
        self._emit("info", msg, ctx)

    def warn(self, msg: str, ctx: Optional[Dict[str, Any]] = None) -> None:
        self._emit("warn", msg, ctx)

    def error(self, msg: str, ctx: Optional[Dict[str, Any]] = None) -> None:
        self._emit("error", msg, ctx)


def get_logger(level: str = "info") -> Logger:
    return Logger(level)
