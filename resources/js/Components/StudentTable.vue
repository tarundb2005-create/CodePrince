<script setup>
import Pagination from './Pagination.vue';
import SolveCounts from './SolveCounts.vue';

defineProps({ students: Object, editable: Boolean, empty: { type: String, default: 'No students match these filters.' } });
defineEmits(['edit']);
</script>

<template>
    <div class="card overflow-hidden">
        <div class="overflow-x-auto">
            <table class="w-full">
                <thead>
                    <tr class="border-b border-line">
                        <th class="th w-14">Rank</th><th class="th">Reg No</th><th class="th">Name</th>
                        <th class="th">Dept</th><th class="th text-center">Year</th><th class="th text-center">Sec</th>
                        <th class="th text-center">Easy</th><th class="th text-center">Med</th><th class="th text-center">Hard</th><th class="th text-center">Total</th><th v-if="editable" class="th"></th>
                    </tr>
                </thead>
                <tbody>
                    <tr v-for="s in students.data" :key="s.id" class="table-row">
                        <td class="td tabular-nums text-muted">#{{ s.rank }}</td>
                        <td class="td font-mono text-xs">{{ s.reg_no }}</td>
                        <td class="td"><p class="font-medium">{{ s.name }}</p><p class="text-xs text-faint">{{ s.email }}</p></td>
                        <td class="td text-muted">{{ s.dept }}</td>
                        <td class="td text-center text-muted">{{ s.year }}</td>
                        <td class="td text-center text-muted">{{ s.section }}</td>
                        <SolveCounts :row="s" />
                        <td v-if="editable" class="td text-right"><button class="btn-secondary btn-sm" @click="$emit('edit', s)">Edit</button></td>
                    </tr>
                    <tr v-if="!students.data.length"><td :colspan="editable ? 11 : 10" class="td py-10 text-center text-muted">{{ empty }}</td></tr>
                </tbody>
            </table>
        </div>
        <Pagination :meta="students" />
    </div>
</template>
