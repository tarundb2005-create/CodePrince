<script setup>
import Icon from './Icon.vue';
import { useTheme } from '@/Composables/useTheme';

const { theme, toggle } = useTheme();
</script>

<template>
    <button class="btn-ghost !p-2" :title="theme === 'dark' ? 'Switch to light theme' : 'Switch to dark theme'" @click="toggle">
        <Icon :name="theme === 'dark' ? 'sun' : 'moon'" />
    </button>
</template>
