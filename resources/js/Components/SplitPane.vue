<script setup>
/**
 * Resizable two-pane container. direction="horizontal" puts panes side by side.
 * The size of the first pane is a percentage and is persisted per `storageKey`.
 */
import { onBeforeUnmount, ref } from 'vue';

const props = defineProps({
    direction: { type: String, default: 'horizontal' },
    initial: { type: Number, default: 50 },
    min: { type: Number, default: 20 },
    max: { type: Number, default: 80 },
    storageKey: String,
});

const saved = props.storageKey ? Number(localStorage.getItem('split:' + props.storageKey)) : 0;
const size = ref(saved >= props.min && saved <= props.max ? saved : props.initial);
const root = ref(null);
const dragging = ref(false);
const horizontal = props.direction === 'horizontal';

function onMove(e) {
    const rect = root.value.getBoundingClientRect();
    const pos = horizontal ? e.clientX - rect.left : e.clientY - rect.top;
    const total = horizontal ? rect.width : rect.height;
    size.value = Math.min(props.max, Math.max(props.min, (pos / total) * 100));
}
function stop() {
    dragging.value = false;
    window.removeEventListener('pointermove', onMove);
    window.removeEventListener('pointerup', stop);
    if (props.storageKey) localStorage.setItem('split:' + props.storageKey, String(Math.round(size.value)));
}
function start(e) {
    e.preventDefault();
    dragging.value = true;
    window.addEventListener('pointermove', onMove);
    window.addEventListener('pointerup', stop);
}
onBeforeUnmount(stop);
</script>

<template>
    <div ref="root" class="flex h-full w-full min-h-0 min-w-0" :class="[horizontal ? 'flex-row' : 'flex-col', dragging && 'select-none']">
        <div class="min-h-0 min-w-0 overflow-hidden" :style="{ [horizontal ? 'width' : 'height']: `calc(${size}% - 3px)` }">
            <slot name="first" />
        </div>
        <div
            class="group relative shrink-0 bg-transparent"
            :class="horizontal ? 'w-1.5 cursor-col-resize' : 'h-1.5 cursor-row-resize'"
            @pointerdown="start"
        >
            <div class="absolute rounded-full bg-line transition group-hover:bg-brand"
                :class="[horizontal ? 'inset-y-0 left-0.5 w-0.5' : 'inset-x-0 top-0.5 h-0.5', dragging && '!bg-brand']"></div>
        </div>
        <div class="min-h-0 min-w-0 flex-1 overflow-hidden">
            <slot name="second" />
        </div>
    </div>
</template>
