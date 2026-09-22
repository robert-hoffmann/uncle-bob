import { ref, watch } from "vue";

export function useSearch(query, fetchResults) {
  const results = ref([]);
  const pending = ref(false);
  const error = ref(null);
  watch(query, async (value) => {
    pending.value = true;
    error.value = null;
    try {
      results.value = await fetchResults(value);
    } catch (failure) {
      error.value = failure;
    } finally {
      pending.value = false;
    }
  }, { immediate: true });
  return { results, pending, error };
}
