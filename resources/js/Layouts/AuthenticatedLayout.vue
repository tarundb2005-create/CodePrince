<script setup>
import AppLayout from './AppLayout.vue';
</script>

<template>
    <AppLayout>
        <slot name="header" />
        <slot />
    </AppLayout>
</template>
