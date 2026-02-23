'use client'

import { useState, useCallback } from 'react'

interface FormState {
  [key: string]: any
}

interface UseFormOptions {
  onSubmit?: (data: FormState) => Promise<void>
  onSuccess?: (data?: any) => void
  onError?: (error: Error) => void
}

export const useForm = (initialState: FormState, options?: UseFormOptions) => {
  const [formState, setFormState] = useState(initialState)
  const [errors, setErrors] = useState<FormState>({})
  const [loading, setLoading] = useState(false)

  const handleChange = useCallback(
    (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement | HTMLSelectElement>) => {
      const { name, value, type } = e.target
      const fieldValue = type === 'checkbox' ? (e.target as HTMLInputElement).checked : value
      setFormState((prev) => ({ ...prev, [name]: fieldValue }))
      if (errors[name]) {
        setErrors((prev) => ({ ...prev, [name]: undefined }))
      }
    },
    [errors]
  )

  const handleSubmit = useCallback(
    async (e: React.FormEvent) => {
      e.preventDefault()
      try {
        setLoading(true)
        await options?.onSubmit?.(formState)
        options?.onSuccess?.(formState)
      } catch (err) {
        const error = err instanceof Error ? err : new Error('Form submission failed')
        setErrors((prev) => ({ ...prev, _global: error.message }))
        options?.onError?.(error)
      } finally {
        setLoading(false)
      }
    },
    [formState, options]
  )

  const reset = useCallback(() => {
    setFormState(initialState)
    setErrors({})
  }, [initialState])

  return { formState, setFormState, errors, setErrors, loading, handleChange, handleSubmit, reset }
}
