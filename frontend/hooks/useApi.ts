'use client'

import { useState, useCallback } from 'react'

interface UseApiOptions {
  onSuccess?: (data: any) => void
  onError?: (error: Error) => void
}

export const useApi = (apiClient: any) => {
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<Error | null>(null)

  const request = useCallback(
    async (method: 'get' | 'post' | 'put' | 'delete' | 'patch', url: string, options?: UseApiOptions, data?: any) => {
      try {
        setLoading(true)
        setError(null)
        const response = await (apiClient[method] as Function)(url, data)
        options?.onSuccess?.(response.data)
        return response.data
      } catch (err) {
        const error = err instanceof Error ? err : new Error('An error occurred')
        setError(error)
        options?.onError?.(error)
        throw error
      } finally {
        setLoading(false)
      }
    },
    [apiClient]
  )

  return { loading, error, get: (url: string, opts?: UseApiOptions) => request('get', url, opts) }
}
