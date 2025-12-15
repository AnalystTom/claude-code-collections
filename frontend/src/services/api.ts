const API_BASE = import.meta.env.VITE_API_URL || 'https://8000-iyfwi50esa70mv0g573jh.e2b.app/api'

export interface Tag {
  id: number
  name: string
  color: string
}

export interface Configuration {
  id: number
  collection_id: number
  type: string
  filename: string
  path: string | null
  content: string
  created_at: string
  updated_at: string
}

export interface Collection {
  id: number
  name: string
  description: string | null
  visibility: string
  starred: number
  created_at: string
  updated_at: string
  configurations: Configuration[]
  tags: Tag[]
}

export interface CollectionSummary {
  id: number
  name: string
  description: string | null
  visibility: string
  starred: number
  created_at: string
  updated_at: string
  config_count: number
  tags: Tag[]
}

async function request<T>(url: string, options?: RequestInit): Promise<T> {
  const res = await fetch(`${API_BASE}${url}`, {
    ...options,
    headers: {
      'Content-Type': 'application/json',
      ...options?.headers
    }
  })
  if (!res.ok) {
    throw new Error(`API error: ${res.status}`)
  }
  return res.json()
}

export const api = {
  collections: {
    list: () => request<CollectionSummary[]>('/collections'),
    get: (id: number) => request<Collection>(`/collections/${id}`),
    create: (data: { name: string; description?: string; visibility?: string }) =>
      request<Collection>('/collections', {
        method: 'POST',
        body: JSON.stringify(data)
      }),
    update: (id: number, data: { name?: string; description?: string; visibility?: string }) =>
      request<Collection>(`/collections/${id}`, {
        method: 'PUT',
        body: JSON.stringify(data)
      }),
    delete: (id: number) =>
      request<{ message: string }>(`/collections/${id}`, { method: 'DELETE' }),
    star: (id: number) =>
      request<{ starred: number }>(`/collections/${id}/star`, { method: 'POST' }),
    addConfiguration: (collectionId: number, config: { type: string; filename: string; path?: string; content: string }) =>
      request<Configuration>(`/collections/${collectionId}/configurations`, {
        method: 'POST',
        body: JSON.stringify(config)
      })
  },
  configurations: {
    get: (id: number) => request<Configuration>(`/configurations/${id}`),
    update: (id: number, data: { filename?: string; content?: string }) =>
      request<Configuration>(`/configurations/${id}`, {
        method: 'PUT',
        body: JSON.stringify(data)
      }),
    delete: (id: number) =>
      request<{ message: string }>(`/configurations/${id}`, { method: 'DELETE' })
  },
  tags: {
    list: () => request<Tag[]>('/tags'),
    create: (data: { name: string; color?: string }) =>
      request<Tag>('/tags', {
        method: 'POST',
        body: JSON.stringify(data)
      })
  },
  search: (q: string, type?: string) => {
    const params = new URLSearchParams({ q })
    if (type) params.append('type', type)
    return request<{ collections: CollectionSummary[]; total: number }>(`/search?${params}`)
  },
  github: {
    createRepo: (data: { name: string; description?: string; private?: boolean; collection_id: number }) =>
      request<{ success: boolean; repo_url: string; message: string }>('/github/create-repo', {
        method: 'POST',
        body: JSON.stringify(data)
      })
  }
}
