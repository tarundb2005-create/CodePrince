<script setup>
import Icon from './Icon.vue';
// f: reactive filter object from useFilters; selects: [{ key, label, options: [{value,label}] }]
defineProps({ f: Object, selects: Array, search: { type: Boolean, default: true } });
defineEmits(['clear']);
</script>

<template>
    <div class="mb-4 flex flex-wrap items-end gap-3">
        <div v-if="search" class="relative min-w-52 flex-1">
            <Icon name="search" :size="15" class="pointer-events-none absolute left-3 top-1/2 -translate-y-1/2 text-faint" />
            <input v-model="f.search" class="input !pl-9" placeholder="Search name, reg no or email" />
        </div>
        <div v-for="s in selects" :key="s.key">
            <label class="label">{{ s.label }}</label>
            <select v-model="f[s.key]" class="input !w-auto min-w-28">
                <option value="">All</option>
                <option v-for="o in s.options" :key="o.value" :value="o.value">{{ o.label }}</option>
            </select>
        </div>
        <button class="btn-ghost btn-sm" @click="$emit('clear')"><Icon name="x" :size="14" /> Clear</button>
    </div>
</template>
