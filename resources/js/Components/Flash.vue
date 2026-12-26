<script setup>
import { computed, ref, watch } from 'vue';
import { usePage } from '@inertiajs/vue3';
import Icon from './Icon.vue';

const page = usePage();
const visible = ref(false);
const message = computed(() => page.props.flash?.success || page.props.flash?.error || null);
const isError = computed(() => !!page.props.flash?.error);
let timer;

watch(
    () => page.props.flash,
    () => {
        if (message.value) {
            visible.value = true;
            clearTimeout(timer);
            timer = setTimeout(() => (visible.value = false), 5000);
        }
    },
    { immediate: true, deep: true },
);
</script>

<template>
    <Transition enter-active-class="transition duration-200" enter-from-class="translate-y-2 opacity-0"
        leave-active-class="transition duration-150" leave-to-class="opacity-0">
        <div v-if="visible && message" class="fixed bottom-5 left-1/2 z-[100] -translate-x-1/2">
            <div class="flex max-w-xl items-start gap-2.5 rounded-lg border px-4 py-3 shadow-pop"
                :class="isError ? 'border-danger/40 bg-layer1 text-danger' : 'border-ok/40 bg-layer1 text-fg'">
                <Icon :name="isError ? 'alert' : 'check'" :class="isError ? 'text-danger' : 'text-ok'" />
                <span class="text-sm">{{ message }}</span>
                <button class="ml-2 text-faint hover:text-fg" @click="visible = false"><Icon name="x" :size="14" /></button>
            </div>
        </div>
    </Transition>
</template>
