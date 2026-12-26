<script setup>
import Icon from './Icon.vue';
defineProps({ icon: { type: String, default: 'file' }, title: String, text: String });
</script>

<template>
    <div class="flex flex-col items-center justify-center px-6 py-14 text-center">
        <div class="mb-3 flex h-12 w-12 items-center justify-center rounded-full bg-layer2 text-faint">
            <Icon :name="icon" :size="22" />
        </div>
        <p class="font-medium text-fg">{{ title }}</p>
        <p v-if="text" class="mt-1 max-w-sm text-muted">{{ text }}</p>
        <div class="mt-4"><slot /></div>
    </div>
</template>
