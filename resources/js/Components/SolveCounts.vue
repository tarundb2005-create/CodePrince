<script setup>
defineProps({ row: Object });
</script>

<template>
    <td class="td text-center tabular-nums text-easy">{{ row.easy }}</td>
    <td class="td text-center tabular-nums text-medium">{{ row.medium }}</td>
    <td class="td text-center tabular-nums text-hard">{{ row.hard }}</td>
    <td class="td text-center font-semibold tabular-nums">{{ row.total }}</td>
</template>
