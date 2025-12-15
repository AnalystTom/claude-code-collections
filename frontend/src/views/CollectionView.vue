<script setup lang="ts">
import { onMounted, ref, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useCollectionsStore } from '../stores/collections'
import { useUIStore } from '../stores/ui'
import { api } from '../services/api'
import DropZone from '../components/DropZone.vue'
import AddConfigModal from '../components/AddConfigModal.vue'

const route = useRoute()
const router = useRouter()
const store = useCollectionsStore()
const ui = useUIStore()

const collectionId = computed(() => Number(route.params.id))

onMounted(() => {
  store.fetchCollection(collectionId.value)
})

function getConfigIcon(type: string) {
  switch (type) {
    case 'claude_md': return 'M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z'
    case 'command': return 'M8 9l3 3-3 3m5 0h3M5 20h14a2 2 0 002-2V6a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z'
    case 'hook': return 'M13.828 10.172a4 4 0 00-5.656 0l-4 4a4 4 0 105.656 5.656l1.102-1.101m-.758-4.899a4 4 0 005.656 0l4-4a4 4 0 00-5.656-5.656l-1.1 1.1'
    case 'skill': return 'M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z'
    case 'settings': return 'M10.325 4.317c.426-1.756 2.924-1.756 3.35 0a1.724 1.724 0 002.573 1.066c1.543-.94 3.31.826 2.37 2.37a1.724 1.724 0 001.065 2.572c1.756.426 1.756 2.924 0 3.35a1.724 1.724 0 00-1.066 2.573c.94 1.543-.826 3.31-2.37 2.37a1.724 1.724 0 00-2.572 1.065c-.426 1.756-2.924 1.756-3.35 0a1.724 1.724 0 00-2.573-1.066c-1.543.94-3.31-.826-2.37-2.37a1.724 1.724 0 00-1.065-2.572c-1.756-.426-1.756-2.924 0-3.35a1.724 1.724 0 001.066-2.573c-.94-1.543.826-3.31 2.37-2.37.996.608 2.296.07 2.572-1.065z'
    default: return 'M7 21h10a2 2 0 002-2V9.414a1 1 0 00-.293-.707l-5.414-5.414A1 1 0 0012.586 3H7a2 2 0 00-2 2v14a2 2 0 002 2z'
  }
}

function getTypeLabel(type: string) {
  switch (type) {
    case 'claude_md': return 'CLAUDE.md'
    case 'command': return 'Command'
    case 'hook': return 'Hook'
    case 'skill': return 'Skill'
    case 'settings': return 'Settings'
    default: return type
  }
}

function getTypeColor(type: string) {
  switch (type) {
    case 'claude_md': return 'bg-blue-100 text-blue-800 dark:bg-blue-900 dark:text-blue-200'
    case 'command': return 'bg-purple-100 text-purple-800 dark:bg-purple-900 dark:text-purple-200'
    case 'hook': return 'bg-orange-100 text-orange-800 dark:bg-orange-900 dark:text-orange-200'
    case 'skill': return 'bg-green-100 text-green-800 dark:bg-green-900 dark:text-green-200'
    case 'settings': return 'bg-gray-100 text-gray-800 dark:bg-gray-700 dark:text-gray-200'
    default: return 'bg-gray-100 text-gray-800 dark:bg-gray-700 dark:text-gray-200'
  }
}

async function handleFileDrop(files: { name: string; content: string; type: string }[]) {
  for (const file of files) {
    await api.collections.addConfiguration(collectionId.value, {
      type: file.type,
      filename: file.name,
      content: file.content
    })
  }
  store.fetchCollection(collectionId.value)
  ui.showToast(`Added ${files.length} configuration(s)`)
}

async function deleteConfig(configId: number) {
  if (confirm('Delete this configuration?')) {
    await api.configurations.delete(configId)
    store.fetchCollection(collectionId.value)
    ui.showToast('Configuration deleted')
  }
}
</script>

<template>
  <div>
    <div class="mb-6">
      <router-link to="/" class="text-indigo-600 hover:text-indigo-700 flex items-center gap-1 mb-4">
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7" />
        </svg>
        Back to Collections
      </router-link>

      <div v-if="store.currentCollection" class="flex items-start justify-between">
        <div>
          <h2 class="text-2xl font-bold">{{ store.currentCollection.name }}</h2>
          <p v-if="store.currentCollection.description" class="text-gray-500 dark:text-gray-400 mt-1">
            {{ store.currentCollection.description }}
          </p>
        </div>
        <button
          @click="ui.showAddConfigModal = true"
          class="px-4 py-2 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700 transition-colors flex items-center gap-2"
        >
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
          </svg>
          Add Configuration
        </button>
      </div>
    </div>

    <DropZone @drop="handleFileDrop" class="mb-6" />

    <div v-if="store.loading" class="flex justify-center py-12">
      <div class="animate-spin rounded-full h-8 w-8 border-b-2 border-indigo-600"></div>
    </div>

    <div v-else-if="store.currentCollection?.configurations.length === 0" class="text-center py-12 border-2 border-dashed border-gray-200 dark:border-gray-700 rounded-lg">
      <svg class="w-12 h-12 mx-auto text-gray-400 mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 13h6m-3-3v6m5 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
      </svg>
      <h3 class="text-lg font-medium mb-2">No configurations yet</h3>
      <p class="text-gray-500 dark:text-gray-400">Drag and drop files or click "Add Configuration" to get started</p>
    </div>

    <div v-else class="space-y-3">
      <div
        v-for="config in store.currentCollection?.configurations"
        :key="config.id"
        class="bg-white dark:bg-gray-800 border border-gray-200 dark:border-gray-700 rounded-lg p-4 hover:border-indigo-300 dark:hover:border-indigo-600 transition-colors"
      >
        <div class="flex items-center justify-between">
          <div class="flex items-center gap-3">
            <div class="w-10 h-10 bg-gray-100 dark:bg-gray-700 rounded-lg flex items-center justify-center">
              <svg class="w-5 h-5 text-gray-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" :d="getConfigIcon(config.type)" />
              </svg>
            </div>
            <div>
              <h4 class="font-medium">{{ config.filename }}</h4>
              <div class="flex items-center gap-2 mt-1">
                <span :class="['px-2 py-0.5 text-xs rounded-full', getTypeColor(config.type)]">
                  {{ getTypeLabel(config.type) }}
                </span>
                <span class="text-sm text-gray-500">{{ config.content.split('\n').length }} lines</span>
              </div>
            </div>
          </div>
          <div class="flex items-center gap-2">
            <router-link
              :to="`/editor/${collectionId}/${config.id}`"
              class="p-2 hover:bg-gray-100 dark:hover:bg-gray-700 rounded-lg transition-colors"
              title="Edit"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
              </svg>
            </router-link>
            <button
              @click="deleteConfig(config.id)"
              class="p-2 hover:bg-red-100 dark:hover:bg-red-900/30 text-red-500 rounded-lg transition-colors"
              title="Delete"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
              </svg>
            </button>
          </div>
        </div>
      </div>
    </div>

    <AddConfigModal
      :open="ui.showAddConfigModal"
      :collection-id="collectionId"
      @close="ui.showAddConfigModal = false"
      @added="ui.showAddConfigModal = false; store.fetchCollection(collectionId)"
    />
  </div>
</template>
