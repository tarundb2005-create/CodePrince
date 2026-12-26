<script setup>
import { computed } from 'vue';

const props = defineProps({ data: { type: Object, default: () => ({}) } });   // { 'YYYY-MM-DD': { total, accepted } }

const iso = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;

const weeks = computed(() => {
    const end = new Date();
    const start = new Date(end);
    start.setDate(start.getDate() - 364);
    start.setDate(start.getDate() - start.getDay());         // align to Sunday
    const out = [];
    for (let d = new Date(start); d <= end; ) {
        const week = [];
        for (let i = 0; i < 7; i++, d.setDate(d.getDate() + 1)) {
            week.push(d > end ? null : { date: iso(d), month: d.getMonth(), ...(props.data[iso(d)] ?? { total: 0, accepted: 0 }) });
        }
        out.push(week);
    }
    return out;
});

const monthLabels = computed(() => weeks.value.map((w, i) => {
    const first = w.find(Boolean);
    const prev = weeks.value[i - 1]?.find(Boolean);
    return first && (!prev || prev.month !== first.month) ? new Date(first.date + 'T00:00').toLocaleString('en', { month: 'short' }) : '';
}));

const level = (c) => (c.total === 0 ? 0 : c.total < 2 ? 1 : c.total < 4 ? 2 : c.total < 7 ? 3 : 4);
const cls = ['bg-layer3', 'bg-ok/25', 'bg-ok/50', 'bg-ok/75', 'bg-ok'];
const total = computed(() => Object.values(props.data).reduce((a, c) => a + c.total, 0));
const days = computed(() => Object.keys(props.data).length);
</script>

<template>
    <div>
        <div class="mb-3 flex items-baseline justify-between text-xs text-muted">
            <span><b class="text-fg">{{ total }}</b> submissions on <b class="text-fg">{{ days }}</b> active days in the last year</span>
            <span class="flex items-center gap-1">Less
                <i v-for="(c, i) in cls" :key="i" class="h-2.5 w-2.5 rounded-sm" :class="c"></i> More</span>
        </div>
        <div class="overflow-x-auto pb-1">
            <div class="inline-flex flex-col gap-1">
                <div class="flex gap-[3px] pl-0 text-[10px] text-faint">
                    <span v-for="(m, i) in monthLabels" :key="i" class="w-[11px] overflow-visible whitespace-nowrap">{{ m }}</span>
                </div>
                <div class="flex gap-[3px]">
                    <div v-for="(w, i) in weeks" :key="i" class="flex flex-col gap-[3px]">
                        <template v-for="(c, j) in w" :key="j">
                            <i v-if="c" class="h-[11px] w-[11px] rounded-sm" :class="cls[level(c)]"
                                :title="`${c.date}: ${c.total} submission(s), ${c.accepted} accepted`"></i>
                            <i v-else class="h-[11px] w-[11px]"></i>
                        </template>
                    </div>
                </div>
            </div>
        </div>
    </div>
</template>
