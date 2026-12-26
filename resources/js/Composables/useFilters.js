import { reactive, watch } from 'vue';
import { router } from '@inertiajs/vue3';

/** Reactive filter state that reloads the page (server-side filtering) when it changes. */
export function useFilters(url, initial, keys) {
    const f = reactive(Object.fromEntries(keys.map((k) => [k, initial?.[k] ?? ''])));
    let t;
    watch(f, () => {
        clearTimeout(t);
        t = setTimeout(() => {
            const q = Object.fromEntries(Object.entries(f).filter(([, v]) => v !== '' && v != null));
            router.get(url(), q, { preserveState: true, preserveScroll: true, replace: true });
        }, 250);
    });
    const clear = () => keys.forEach((k) => (f[k] = ''));
    const query = () => Object.fromEntries(Object.entries(f).filter(([, v]) => v !== '' && v != null));
    return { f, clear, query };
}
