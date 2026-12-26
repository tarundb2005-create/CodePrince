<script setup>
import { computed, ref, watch } from 'vue';
import Icon from '@/Components/Icon.vue';
import { statusMeta, isPending } from '@/Composables/submission';

/**
 * Renders either a sample "Run" result  ({ results: [...], error })
 * or a full submission result ({ status, passed_count, total_count, ... }).
 */
const props = defineProps({ kind: String, run: Object, submission: Object });

const active = ref(0);
watch(() => props.run, () => (active.value = 0));

const cases = computed(() => props.run?.results ?? []);
const meta = computed(() => (props.submission ? statusMeta(props.submission.status) : null));
</script>

<template>
    <!-- Sample run -->
    <div v-if="kind === 'run' && run">
        <div v-if="run.error" class="rounded-lg bg-danger/10 p-3">
            <p class="mb-1 text-sm font-semibold text-danger">{{ run.title || 'Error' }}</p>
            <pre class="whitespace-pre-wrap break-words font-mono text-xs text-danger/90">{{ run.error }}</pre>
        </div>
        <template v-else>
            <p class="mb-3 text-lg font-semibold" :class="cases.every((c) => c.passed !== false) ? 'text-ok' : 'text-danger'">
                {{ cases.every((c) => c.passed !== false) ? 'Finished' : 'Wrong Answer' }}
                <span v-if="cases.some((c) => c.time)" class="ml-2 text-xs font-normal text-faint">
                    Runtime: {{ Math.max(...cases.map((c) => c.time || 0)) }} ms
                </span>
            </p>
            <div class="mb-3 flex flex-wrap gap-2">
                <button v-for="(c, i) in cases" :key="i" class="inline-flex items-center gap-1.5 rounded-lg px-3 py-1.5 text-xs font-medium transition"
                    :class="active === i ? 'bg-layer3 text-fg' : 'bg-layer2 text-muted hover:text-fg'" @click="active = i">
                    <span class="h-1.5 w-1.5 rounded-full" :class="c.passed === false ? 'bg-danger' : c.passed ? 'bg-ok' : 'bg-faint'"></span>
                    Case {{ i + 1 }}
                </button>
            </div>
            <div v-if="cases[active]" class="space-y-3">
                <div v-if="cases[active].error" class="rounded-lg bg-danger/10 p-3">
                    <pre class="whitespace-pre-wrap break-words font-mono text-xs text-danger">{{ cases[active].error }}</pre>
                </div>
                <div v-for="[label, val] in [['Input', cases[active].input], ['Output', cases[active].output], ['Expected', cases[active].expected]]" :key="label">
                    <template v-if="val != null && !(label === 'Output' && cases[active].error)">
                        <p class="mb-1 text-xs text-faint">{{ label }}</p>
                        <pre class="whitespace-pre-wrap rounded-lg bg-layer2 px-3 py-2 font-mono text-[13px]">{{ val === '' ? '(empty)' : val }}</pre>
                    </template>
                </div>
            </div>
        </template>
    </div>

    <!-- Full submission -->
    <div v-else-if="kind === 'submit' && submission">
        <div v-if="isPending(submission.status)" class="flex items-center gap-3 py-6 text-info">
            <Icon name="loader" :size="20" class="animate-spin" />
            <div>
                <p class="font-semibold">{{ meta.label }}</p>
                <p class="text-xs text-faint">Your code is being checked against the test cases.</p>
            </div>
        </div>
        <template v-else>
            <div class="flex flex-wrap items-baseline gap-x-4 gap-y-1">
                <p class="text-lg font-semibold" :class="meta.cls">{{ meta.label }}</p>
                <p class="text-xs text-muted">
                    <span class="font-medium text-fg">{{ submission.passed_count }} / {{ submission.total_count }}</span> test cases passed
                    <span v-if="submission.runtime_ms != null"> · Runtime {{ submission.runtime_ms }} ms</span>
                </p>
            </div>

            <div v-if="submission.error" class="mt-3 rounded-lg bg-danger/10 p-3">
                <pre class="max-h-48 overflow-auto whitespace-pre-wrap break-words font-mono text-xs text-danger">{{ submission.error }}</pre>
            </div>

            <div v-if="submission.status === 'wrong'" class="mt-3 space-y-3">
                <p v-if="submission.failed_index != null && !submission.errorneous_tc" class="text-xs text-muted">
                    Failed on hidden test case #{{ submission.failed_index + 1 }}.
                </p>
                <template v-for="[label, val] in [['Input', submission.errorneous_tc], ['Expected', submission.expected_output], ['Your output', submission.actual_output]]" :key="label">
                    <div v-if="val != null && val !== ''">
                        <p class="mb-1 text-xs text-faint">{{ label }}</p>
                        <pre class="max-h-40 overflow-auto whitespace-pre-wrap rounded-lg bg-layer2 px-3 py-2 font-mono text-[13px]">{{ val }}</pre>
                    </div>
                </template>
            </div>
        </template>
    </div>
</template>
