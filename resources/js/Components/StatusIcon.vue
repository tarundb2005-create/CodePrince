<script setup>
import Icon from './Icon.vue';
defineProps({ status: String });
</script>

<template>
    <span class="inline-flex w-5 justify-center">
        <Icon v-if="status === 'solved'" name="check" :size="16" stroke="2.5" class="text-ok" title="Solved" />
        <span v-else-if="status === 'attempted'" class="h-2 w-2 rounded-full bg-medium" title="Attempted"></span>
        <span v-else class="h-1.5 w-1.5 rounded-full bg-line"></span>
    </span>
</template>
