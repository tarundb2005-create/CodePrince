<script setup>
import { ref, computed } from 'vue';
import { useForm, usePage } from '@inertiajs/vue3';
import Icon from './Icon.vue';

const props = defineProps({ title: String, help: String, postUrl: String, templateUrl: String, columns: Array });

const form = useForm({ file: null });
const input = ref(null);
const errors = computed(() => usePage().props.flash?.import_errors ?? []);

const upload = () => form.post(props.postUrl, {
    forceFormData: true,
    onSuccess: () => { form.reset(); if (input.value) input.value.value = ''; },
});
</script>

<template>
    <section class="card p-5">
        <div class="flex flex-wrap items-start justify-between gap-3">
            <div>
                <h2 class="font-semibold">{{ title }}</h2>
                <p class="mt-1 max-w-2xl text-xs text-muted">{{ help }}</p>
            </div>
            <a :href="templateUrl" class="btn-secondary btn-sm"><Icon name="download" :size="14" /> Template</a>
        </div>
        <p v-if="columns" class="mt-3 text-xs text-faint">Columns: <span class="font-mono">{{ columns.join(' · ') }}</span></p>
        <form class="mt-4 flex flex-wrap items-center gap-3" @submit.prevent="upload">
            <input ref="input" type="file" accept=".xlsx,.csv" @input="form.file = $event.target.files[0]"
                class="block text-xs text-muted file:mr-3 file:rounded-lg file:border-0 file:bg-layer2 file:px-3 file:py-2 file:text-xs file:font-medium file:text-fg hover:file:bg-layer3" />
            <button class="btn-primary btn-sm" :disabled="!form.file || form.processing">
                <Icon :name="form.processing ? 'loader' : 'upload'" :size="14" :class="form.processing && 'animate-spin'" /> Upload Excel
            </button>
        </form>
        <p v-if="form.errors.file" class="field-error mt-2">{{ form.errors.file }}</p>
        <ul v-if="errors.length" class="mt-4 max-h-40 space-y-1 overflow-auto rounded-lg bg-danger/10 p-3 text-xs text-danger">
            <li v-for="(e, i) in errors" :key="i">{{ e }}</li>
        </ul>
    </section>
</template>
