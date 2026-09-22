<script setup lang="ts">
const route = useRoute();
const { data: item, status, error } = await useAsyncData(
  "item",
  () => $fetch<{ id: string; title: string }>(`/api/items/${route.params.id}`),
);
</script>

<template>
  <p v-if="status === 'pending'">Loading item...</p>
  <p v-else-if="error" role="alert">Could not load this item.</p>
  <h1 v-else-if="item">{{ item.title }}</h1>
</template>
