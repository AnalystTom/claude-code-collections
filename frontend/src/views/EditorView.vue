<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { api, type Configuration } from '../services/api'
import { useUIStore } from '../stores/ui'

const route = useRoute()
const router = useRouter()
const ui = useUIStore()

const config = ref<Configuration | null>(null)
const content = ref('')
const loading = ref(true)
const saving = ref(false)

const collectionId = Number(route.params.collectionId)
const configId = Number(route.params.configId)

onMounted(async () => {
  try {
    config.value = await api.configurations.get(configId)
    content.value = config.value.content
  } catch (e) {
    ui.showToast('Failed to load configuration', 'error')
  } finally {
    loading.value = false
  }
})

async function save() {
  saving.value = true
  try {
    await api.configurations.update(configId, { content: content.value })
    ui.showToast('Configuration saved')
  } catch (e) {
    ui.showToast('Failed to save', 'error')
  } finally {
    saving.value = false
  }
}

function goBack() {
  router.push(`/collection/${collectionId}`)
}
</script>

<template>
  <div class="h-[calc(100vh-12rem)]">
    <div class="flex items-center justify-between mb-4">
      <div class="flex items-center gap-4">
        <button
          @click="goBack"
          class="p-2 hover:bg-gray-100 dark:hover:bg-gray-700 rounded-lg transition-colors"
        >
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7" />
          </svg>
        </button>
        <div v-if="config">
          <h2 class="text-xl font-semibold">{{ config.filename }}</h2>
          <p class="text-sm text-gray-500">{{ config.type }}</p>
        </div>
      </div>
      <button
        @click="save"
        :disabled="saving"
        class="px-4 py-2 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700 transition-colors disabled:opacity-50 flex items-center gap-2"
      >
        <svg v-if="saving" class="animate-spin w-4 h-4" fill="none" viewBox="0 0 24 24">
          <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
          <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
        </svg>
        Save
      </button>
    </div>

    <div v-if="loading" class="flex justify-center py-12">
      <div class="animate-spin rounded-full h-8 w-8 border-b-2 border-indigo-600"></div>
    </div>

    <div v-else class="h-full">
      <textarea
        v-model="content"
        class="w-full h-full p-4 font-mono text-sm bg-gray-900 text-gray-100 rounded-lg border border-gray-700 focus:ring-2 focus:ring-indigo-500 focus:border-transparent resize-none"
        spellcheck="false"
      ></textarea>
    </div>
  </div>
</template>
