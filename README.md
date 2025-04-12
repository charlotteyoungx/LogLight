# LogLight

A lightweight, language-agnostic logging toolkit and CLI for solo projects.

LogLight helps you standardize log formats across small scripts and apps.
It includes:

- A minimal JSON log schema (level, ts, msg, ctx)
- Reference implementations: Python and Node.js
- A tiny CLI to tail/pretty-print structured logs
- Examples and sample configs

This repository is intentionally built incrementally to mirror how a
weekend/evening solo project might evolve.

Planned features:
- Pretty printer with level coloring
- File and stdout backends
- Simple rotation policy (size-based)
- Redaction of sensitive keys
- Optional timestamps normalization

Quickstart (Python):
```
from loglight import get_logger
log = get_logger("info")
log.info("hello", {"user":"u1"})
```

Quickstart (Node.js):
```
const { Logger } = require('./js/loglight');
const log = new Logger('info');
log.info('hello', { user: 'u1' });
```

License: MIT
