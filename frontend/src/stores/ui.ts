import { defineStore } from 'pinia'
import { ref, watchEffect } from 'vue'
import { useLocalStorage } from '@vueuse/core'

export const useUIStore = defineStore('ui', () => {
  const darkMode = useLocalStorage('darkMode', true)
  const showCreateModal = ref(false)
  const showAddConfigModal = ref(false)
  const toast = ref<{ message: string; type: 'success' | 'error' } | null>(null)

  function toggleDarkMode() {
    darkMode.value = !darkMode.value
  }

  function showToast(message: string, type: 'success' | 'error' = 'success') {
    toast.value = { message, type }
    setTimeout(() => {
      toast.value = null
    }, 3000)
  }

  watchEffect(() => {
    document.documentElement.classList.toggle('dark', darkMode.value)
  })

  return {
    darkMode,
    showCreateModal,
    showAddConfigModal,
    toast,
    toggleDarkMode,
    showToast
  }
})
