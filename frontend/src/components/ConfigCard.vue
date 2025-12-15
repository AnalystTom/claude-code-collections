<script setup lang="ts">
import type { CollectionSummary } from '../services/api'

defineProps<{
  collection: CollectionSummary
}>()

const emit = defineEmits<{
  star: []
  delete: []
}>()
</script>

<template>
  <router-link
    :to="`/collection/${collection.id}`"
    class="block bg-white dark:bg-gray-800 border border-gray-200 dark:border-gray-700 rounded-lg p-5 hover:border-indigo-300 dark:hover:border-indigo-600 transition-colors group"
  >
    <div class="flex items-start justify-between mb-3">
      <div class="w-10 h-10 bg-indigo-100 dark:bg-indigo-900/30 rounded-lg flex items-center justify-center">
        <svg class="w-5 h-5 text-indigo-600 dark:text-indigo-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 012-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10" />
        </svg>
      </div>
      <div class="flex items-center gap-1">
        <button
          @click.prevent="emit('star')"
          class="p-1.5 hover:bg-gray-100 dark:hover:bg-gray-700 rounded transition-colors"
          :class="collection.starred ? 'text-yellow-500' : 'text-gray-400'"
        >
          <svg class="w-5 h-5" :fill="collection.starred ? 'currentColor' : 'none'" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11.049 2.927c.3-.921 1.603-.921 1.902 0l1.519 4.674a1 1 0 00.95.69h4.915c.969 0 1.371 1.24.588 1.81l-3.976 2.888a1 1 0 00-.363 1.118l1.518 4.674c.3.922-.755 1.688-1.538 1.118l-3.976-2.888a1 1 0 00-1.176 0l-3.976 2.888c-.783.57-1.838-.197-1.538-1.118l1.518-4.674a1 1 0 00-.363-1.118l-3.976-2.888c-.784-.57-.38-1.81.588-1.81h4.914a1 1 0 00.951-.69l1.519-4.674z" />
          </svg>
        </button>
        <button
          @click.prevent="emit('delete')"
          class="p-1.5 hover:bg-red-100 dark:hover:bg-red-900/30 text-gray-400 hover:text-red-500 rounded transition-colors opacity-0 group-hover:opacity-100"
        >
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
          </svg>
        </button>
      </div>
    </div>

    <h3 class="font-semibold text-lg mb-1">{{ collection.name }}</h3>
    <p v-if="collection.description" class="text-gray-500 dark:text-gray-400 text-sm mb-3 line-clamp-2">
      {{ collection.description }}
    </p>

    <div class="flex items-center justify-between text-sm">
      <span class="text-gray-500 dark:text-gray-400">
        {{ collection.config_count }} configuration{{ collection.config_count !== 1 ? 's' : '' }}
      </span>
      <div class="flex gap-1">
        <span
          v-for="tag in collection.tags.slice(0, 3)"
          :key="tag.id"
          :style="{ backgroundColor: tag.color + '20', color: tag.color }"
          class="px-2 py-0.5 text-xs rounded-full"
        >
          {{ tag.name }}
        </span>
      </div>
    </div>
  </router-link>
</template>
