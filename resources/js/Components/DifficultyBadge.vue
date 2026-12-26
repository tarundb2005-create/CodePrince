<script setup>
import { computed } from 'vue';

const props = defineProps({ name: String, pill: Boolean });

const cls = computed(() => ({
    Easy: 'text-easy bg-easy/10',
    Medium: 'text-medium bg-medium/10',
    Hard: 'text-hard bg-hard/10',
}[props.name] ?? 'text-muted bg-layer2'));
</script>

<template>
    <span v-if="pill" class="inline-flex rounded-full px-2.5 py-0.5 text-xs font-medium" :class="cls">{{ name }}</span>
    <span v-else class="font-medium" :class="cls.split(' ')[0]">{{ name }}</span>
</template>
