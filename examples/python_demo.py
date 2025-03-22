from loglight import get_logger

log = get_logger("debug")
log.info("started", {"port": 5000})
log.debug("db connected", {"latency_ms": 12})
log.warn("cache miss", {"key": "user:42"})
log.error("failed to save", {"code": "E42"})

