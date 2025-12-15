<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { useCollectionsStore } from '../stores/collections'
import { useUIStore } from '../stores/ui'
import ConfigCard from '../components/ConfigCard.vue'
import SearchBar from '../components/SearchBar.vue'
import CreateCollectionModal from '../components/CreateCollectionModal.vue'

const store = useCollectionsStore()
const ui = useUIStore()

onMounted(() => {
  store.fetchCollections()
})

function handleSearch(query: string) {
  if (query) {
    store.searchCollections(query)
  } else {
    store.fetchCollections()
  }
}
</script>

<template>
  <div>
    <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-8">
      <div>
        <h2 class="text-2xl font-bold">Your Collections</h2>
        <p class="text-gray-500 dark:text-gray-400 mt-1">Manage your Claude Code configurations</p>
      </div>
      <button
        @click="ui.showCreateModal = true"
        class="px-4 py-2 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700 transition-colors flex items-center gap-2"
      >
        <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
        </svg>
        New Collection
      </button>
    </div>

    <SearchBar @search="handleSearch" class="mb-6" />

    <div v-if="store.loading" class="flex justify-center py-12">
      <div class="animate-spin rounded-full h-8 w-8 border-b-2 border-indigo-600"></div>
    </div>

    <div v-else-if="store.error" class="text-center py-12 text-red-500">
      {{ store.error }}
    </div>

    <div v-else-if="store.collections.length === 0" class="text-center py-12">
      <div class="w-16 h-16 mx-auto mb-4 bg-gray-100 dark:bg-gray-800 rounded-full flex items-center justify-center">
        <svg class="w-8 h-8 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 012-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10" />
        </svg>
      </div>
      <h3 class="text-lg font-medium mb-2">No collections yet</h3>
      <p class="text-gray-500 dark:text-gray-400 mb-4">Create your first collection to start organizing Claude Code configurations</p>
      <button
        @click="ui.showCreateModal = true"
        class="px-4 py-2 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700 transition-colors"
      >
        Create Collection
      </button>
    </div>

    <div v-else class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
      <ConfigCard
        v-for="collection in store.collections"
        :key="collection.id"
        :collection="collection"
        @star="store.toggleStar(collection.id)"
        @delete="store.deleteCollection(collection.id)"
      />
    </div>

    <CreateCollectionModal
      :open="ui.showCreateModal"
      @close="ui.showCreateModal = false"
      @created="ui.showCreateModal = false; store.fetchCollections()"
    />
  </div>
</template>
