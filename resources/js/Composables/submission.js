export const LANGUAGES = { 71: 'Python 3', 62: 'Java', 54: 'C++', 50: 'C', 63: 'JavaScript' };

const META = {
    right: { label: 'Accepted', cls: 'text-ok', bg: 'bg-ok/10' },
    wrong: { label: 'Wrong Answer', cls: 'text-danger', bg: 'bg-danger/10' },
    error: { label: 'Runtime / Compile Error', cls: 'text-danger', bg: 'bg-danger/10' },
    tle: { label: 'Time Limit Exceeded', cls: 'text-medium', bg: 'bg-medium/10' },
    mle: { label: 'Memory Limit Exceeded', cls: 'text-medium', bg: 'bg-medium/10' },
    queued: { label: 'In queue…', cls: 'text-info', bg: 'bg-info/10' },
    processing: { label: 'Judging…', cls: 'text-info', bg: 'bg-info/10' },
};

export const statusMeta = (s) => META[s] ?? { label: s, cls: 'text-muted', bg: 'bg-layer2' };
export const isPending = (s) => s === 'queued' || s === 'processing';

export function timeAgo(iso) {
    const secs = Math.max(0, (Date.now() - new Date(iso).getTime()) / 1000);
    if (secs < 60) return 'just now';
    const units = [[60, 'minute'], [3600, 'hour'], [86400, 'day'], [2592000, 'month']];
    let label = 'minute', div = 60;
    for (const [d, l] of units) { if (secs >= d) { div = d; label = l; } }
    const n = Math.floor(secs / div);
    return `${n} ${label}${n > 1 ? 's' : ''} ago`;
}
