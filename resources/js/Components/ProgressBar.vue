<script setup>
import { computed } from 'vue';
const props = defineProps({ value: Number, max: Number });
const pct = computed(() => (props.max ? Math.round((props.value / props.max) * 100) : 0));
</script>

<template>
    <div class="h-1.5 w-full overflow-hidden rounded-full bg-layer3">
        <div class="h-full rounded-full bg-ok transition-all" :style="{ width: pct + '%' }"></div>
    </div>
</template>
