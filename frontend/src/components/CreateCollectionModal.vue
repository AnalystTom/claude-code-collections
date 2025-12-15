<script setup lang="ts">
import { ref, watch } from 'vue'
import { useCollectionsStore } from '../stores/collections'
import { useUIStore } from '../stores/ui'

const props = defineProps<{
  open: boolean
}>()

const emit = defineEmits<{
  close: []
  created: []
}>()

const store = useCollectionsStore()
const ui = useUIStore()

const name = ref('')
const description = ref('')
const loading = ref(false)

watch(() => props.open, (isOpen) => {
  if (isOpen) {
    name.value = ''
    description.value = ''
  }
})

async function create() {
  if (!name.value.trim()) return

  loading.value = true
  try {
    await store.createCollection(name.value, description.value)
    ui.showToast('Collection created')
    emit('created')
  } catch (e) {
    ui.showToast('Failed to create collection', 'error')
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <Teleport to="body">
    <Transition name="modal">
      <div v-if="open" class="fixed inset-0 z-50 flex items-center justify-center p-4">
        <div class="absolute inset-0 bg-black/50" @click="emit('close')"></div>
        <div class="relative bg-white dark:bg-gray-800 rounded-xl shadow-xl w-full max-w-md p-6">
          <h3 class="text-xl font-semibold mb-4">Create New Collection</h3>

          <div class="space-y-4">
            <div>
              <label class="block text-sm font-medium mb-1">Name</label>
              <input
                v-model="name"
                type="text"
                placeholder="My Python Tools"
                class="w-full px-3 py-2 border border-gray-200 dark:border-gray-700 rounded-lg bg-white dark:bg-gray-900 focus:ring-2 focus:ring-indigo-500 focus:border-transparent"
              />
            </div>

            <div>
              <label class="block text-sm font-medium mb-1">Description (optional)</label>
              <textarea
                v-model="description"
                rows="3"
                placeholder="A collection of Python development utilities..."
                class="w-full px-3 py-2 border border-gray-200 dark:border-gray-700 rounded-lg bg-white dark:bg-gray-900 focus:ring-2 focus:ring-indigo-500 focus:border-transparent resize-none"
              ></textarea>
            </div>
          </div>

          <div class="flex justify-end gap-3 mt-6">
            <button
              @click="emit('close')"
              class="px-4 py-2 text-gray-600 dark:text-gray-400 hover:bg-gray-100 dark:hover:bg-gray-700 rounded-lg transition-colors"
            >
              Cancel
            </button>
            <button
              @click="create"
              :disabled="!name.trim() || loading"
              class="px-4 py-2 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700 transition-colors disabled:opacity-50"
            >
              {{ loading ? 'Creating...' : 'Create' }}
            </button>
          </div>
        </div>
      </div>
    </Transition>
  </Teleport>
</template>

<style>
.modal-enter-active,
.modal-leave-active {
  transition: all 0.2s ease;
}
.modal-enter-from,
.modal-leave-to {
  opacity: 0;
}
.modal-enter-from .relative,
.modal-leave-to .relative {
  transform: scale(0.95);
}
</style>
