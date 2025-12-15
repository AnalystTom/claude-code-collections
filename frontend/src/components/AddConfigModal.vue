<script setup lang="ts">
import { ref, watch } from 'vue'
import { api } from '../services/api'
import { useUIStore } from '../stores/ui'

const props = defineProps<{
  open: boolean
  collectionId: number
}>()

const emit = defineEmits<{
  close: []
  added: []
}>()

const ui = useUIStore()

const type = ref('command')
const filename = ref('')
const content = ref('')
const loading = ref(false)

const configTypes = [
  { value: 'claude_md', label: 'CLAUDE.md', defaultFile: 'CLAUDE.md' },
  { value: 'command', label: 'Command', defaultFile: 'my-command.md' },
  { value: 'hook', label: 'Hook', defaultFile: 'hook.py' },
  { value: 'skill', label: 'Skill', defaultFile: 'SKILL.md' },
  { value: 'settings', label: 'Settings', defaultFile: 'settings.json' }
]

watch(() => props.open, (isOpen) => {
  if (isOpen) {
    type.value = 'command'
    filename.value = ''
    content.value = ''
  }
})

watch(type, (newType) => {
  const t = configTypes.find(c => c.value === newType)
  if (t && !filename.value) {
    filename.value = t.defaultFile
  }
})

async function add() {
  if (!filename.value.trim() || !content.value.trim()) return

  loading.value = true
  try {
    await api.collections.addConfiguration(props.collectionId, {
      type: type.value,
      filename: filename.value,
      content: content.value
    })
    ui.showToast('Configuration added')
    emit('added')
  } catch (e) {
    ui.showToast('Failed to add configuration', 'error')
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
        <div class="relative bg-white dark:bg-gray-800 rounded-xl shadow-xl w-full max-w-2xl p-6">
          <h3 class="text-xl font-semibold mb-4">Add Configuration</h3>

          <div class="space-y-4">
            <div class="grid grid-cols-2 gap-4">
              <div>
                <label class="block text-sm font-medium mb-1">Type</label>
                <select
                  v-model="type"
                  class="w-full px-3 py-2 border border-gray-200 dark:border-gray-700 rounded-lg bg-white dark:bg-gray-900 focus:ring-2 focus:ring-indigo-500 focus:border-transparent"
                >
                  <option v-for="t in configTypes" :key="t.value" :value="t.value">
                    {{ t.label }}
                  </option>
                </select>
              </div>

              <div>
                <label class="block text-sm font-medium mb-1">Filename</label>
                <input
                  v-model="filename"
                  type="text"
                  placeholder="my-command.md"
                  class="w-full px-3 py-2 border border-gray-200 dark:border-gray-700 rounded-lg bg-white dark:bg-gray-900 focus:ring-2 focus:ring-indigo-500 focus:border-transparent"
                />
              </div>
            </div>

            <div>
              <label class="block text-sm font-medium mb-1">Content</label>
              <textarea
                v-model="content"
                rows="12"
                placeholder="Enter configuration content..."
                class="w-full px-3 py-2 border border-gray-200 dark:border-gray-700 rounded-lg bg-gray-900 text-gray-100 font-mono text-sm focus:ring-2 focus:ring-indigo-500 focus:border-transparent resize-none"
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
              @click="add"
              :disabled="!filename.trim() || !content.trim() || loading"
              class="px-4 py-2 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700 transition-colors disabled:opacity-50"
            >
              {{ loading ? 'Adding...' : 'Add Configuration' }}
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
</style>
