<script setup lang="ts">
import { ref } from 'vue'

const emit = defineEmits<{
  drop: [files: { name: string; content: string; type: string }[]]
}>()

const isDragging = ref(false)

function detectType(filename: string, content: string): string {
  if (filename === 'CLAUDE.md') return 'claude_md'
  if (filename === 'settings.json') return 'settings'
  if (filename === 'SKILL.md') return 'skill'
  if (filename.endsWith('.py')) return 'hook'
  if (content.includes('---\n') && content.includes('description:')) return 'command'
  return 'command'
}

async function handleDrop(e: DragEvent) {
  isDragging.value = false
  const items = e.dataTransfer?.items
  if (!items) return

  const files: { name: string; content: string; type: string }[] = []

  for (const item of items) {
    if (item.kind === 'file') {
      const file = item.getAsFile()
      if (file && (file.name.endsWith('.md') || file.name.endsWith('.py') || file.name.endsWith('.json'))) {
        const content = await file.text()
        files.push({
          name: file.name,
          content,
          type: detectType(file.name, content)
        })
      }
    }
  }

  if (files.length > 0) {
    emit('drop', files)
  }
}
</script>

<template>
  <div
    @dragover.prevent="isDragging = true"
    @dragleave.prevent="isDragging = false"
    @drop.prevent="handleDrop"
    :class="[
      'border-2 border-dashed rounded-lg p-8 text-center transition-colors',
      isDragging
        ? 'border-indigo-500 bg-indigo-50 dark:bg-indigo-900/20'
        : 'border-gray-200 dark:border-gray-700 hover:border-gray-300 dark:hover:border-gray-600'
    ]"
  >
    <svg class="w-10 h-10 mx-auto text-gray-400 mb-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12" />
    </svg>
    <p class="text-gray-600 dark:text-gray-400 mb-1">
      <span v-if="isDragging" class="text-indigo-600 dark:text-indigo-400 font-medium">Drop files here</span>
      <span v-else>Drag and drop configuration files here</span>
    </p>
    <p class="text-sm text-gray-400">
      Supports .md, .py, .json files
    </p>
  </div>
</template>
