'use client'

import { useState } from 'react'

interface SearchFormProps {
  placeholder?: string
  onSearch: (query: string) => void
}

export default function SearchForm({ placeholder = 'Search...', onSearch }: SearchFormProps) {
  const [query, setQuery] = useState('')

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const value = e.target.value
    setQuery(value)
    onSearch(value)
  }

  const handleClear = () => {
    setQuery('')
    onSearch('')
  }

  return (
    <div className="relative">
      <input
        type="text"
        value={query}
        onChange={handleChange}
        placeholder={placeholder}
        className="input-field pr-10"
      />
      {query && (
        <button
          onClick={handleClear}
          className="absolute right-3 top-1/2 transform -translate-y-1/2 text-slate-400 hover:text-white"
        >
          x
        </button>
      )}
    </div>
  )
}
