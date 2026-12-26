<script setup>
import { Link } from '@inertiajs/vue3';
import Icon from './Icon.vue';

defineProps({ meta: { type: Object, required: true } });
</script>

<template>
    <div v-if="meta.last_page > 1" class="flex items-center justify-between px-4 py-3 text-xs text-muted">
        <span>{{ meta.from }}–{{ meta.to }} of {{ meta.total }}</span>
        <div class="flex items-center gap-1">
            <component :is="meta.prev_page_url ? Link : 'span'" :href="meta.prev_page_url" preserve-scroll
                class="btn-ghost btn-sm" :class="{ 'pointer-events-none opacity-40': !meta.prev_page_url }">
                <Icon name="chevron-left" :size="14" /> Prev
            </component>
            <span class="px-2">Page {{ meta.current_page }} / {{ meta.last_page }}</span>
            <component :is="meta.next_page_url ? Link : 'span'" :href="meta.next_page_url" preserve-scroll
                class="btn-ghost btn-sm" :class="{ 'pointer-events-none opacity-40': !meta.next_page_url }">
                Next <Icon name="chevron-right" :size="14" />
            </component>
        </div>
    </div>
</template>
