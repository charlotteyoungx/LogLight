LogLight JSON Log Schema

Fields:
- level: string, one of debug|info|warn|error
- ts: ISO8601 string
- msg: short message
- ctx: object with arbitrary extra keys (optional)

Example:
{"level":"info","ts":"2025-03-21T20:11:03.124Z","msg":"started","ctx":{"port":8080}}

