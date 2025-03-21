const levels = { debug: 10, info: 20, warn: 30, error: 40 };

function ts() {
  return new Date().toISOString();
}

class Logger {
  constructor(level = 'info', stream = process.stdout) {
    this.level = level;
    this.stream = stream;
  }
  _emit(level, msg, ctx) {
    if (levels[level] < (levels[this.level] ?? 20)) return;
    const payload = { level, ts: ts(), msg };
    if (ctx && Object.keys(ctx).length) payload.ctx = ctx;
    this.stream.write(JSON.stringify(payload) + '\n');
  }
  debug(msg, ctx) { this._emit('debug', msg, ctx); }
  info(msg, ctx) { this._emit('info', msg, ctx); }
  warn(msg, ctx) { this._emit('warn', msg, ctx); }
  error(msg, ctx) { this._emit('error', msg, ctx); }
}

module.exports = { Logger };

