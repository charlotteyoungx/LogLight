const { Logger } = require('../js/loglight');
const log = new Logger('debug');

log.info('started', { port: 5000 });
log.debug('db connected', { latency_ms: 9 });
log.warn('cache miss', { key: 'user:42' });
log.error('failed to save', { code: 'E42' });

