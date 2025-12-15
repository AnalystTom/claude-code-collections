import { defineStore } from 'pinia'
import { ref } from 'vue'
import { api, type CollectionSummary, type Collection } from '../services/api'

export const useCollectionsStore = defineStore('collections', () => {
  const collections = ref<CollectionSummary[]>([])
  const currentCollection = ref<Collection | null>(null)
  const loading = ref(false)
  const error = ref<string | null>(null)

  async function fetchCollections() {
    loading.value = true
    error.value = null
    try {
      collections.value = await api.collections.list()
    } catch (e) {
      error.value = e instanceof Error ? e.message : 'Failed to fetch collections'
    } finally {
      loading.value = false
    }
  }

  async function fetchCollection(id: number) {
    loading.value = true
    error.value = null
    try {
      currentCollection.value = await api.collections.get(id)
    } catch (e) {
      error.value = e instanceof Error ? e.message : 'Failed to fetch collection'
    } finally {
      loading.value = false
    }
  }

  async function createCollection(name: string, description?: string) {
    try {
      const newCollection = await api.collections.create({ name, description })
      await fetchCollections()
      return newCollection
    } catch (e) {
      error.value = e instanceof Error ? e.message : 'Failed to create collection'
      throw e
    }
  }

  async function deleteCollection(id: number) {
    try {
      await api.collections.delete(id)
      await fetchCollections()
    } catch (e) {
      error.value = e instanceof Error ? e.message : 'Failed to delete collection'
      throw e
    }
  }

  async function toggleStar(id: number) {
    try {
      await api.collections.star(id)
      await fetchCollections()
    } catch (e) {
      error.value = e instanceof Error ? e.message : 'Failed to toggle star'
    }
  }

  async function searchCollections(query: string) {
    loading.value = true
    try {
      const result = await api.search(query)
      collections.value = result.collections
    } catch (e) {
      error.value = e instanceof Error ? e.message : 'Search failed'
    } finally {
      loading.value = false
    }
  }

  return {
    collections,
    currentCollection,
    loading,
    error,
    fetchCollections,
    fetchCollection,
    createCollection,
    deleteCollection,
    toggleStar,
    searchCollections
  }
})
