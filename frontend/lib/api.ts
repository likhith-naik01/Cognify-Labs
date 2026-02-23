import axios, { AxiosInstance, AxiosError } from 'axios'

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:4001/api/v1'

interface ApiError {
  detail: string
  status_code?: number
}

export class ApiClient {
  private client: AxiosInstance

  constructor(baseURL: string = API_BASE_URL) {
    this.client = axios.create({
      baseURL,
      headers: {
        'Content-Type': 'application/json',
      },
      timeout: 30000,
    })

    this.setupInterceptors()
  }

  private setupInterceptors() {
    this.client.interceptors.response.use(
      (response) => response,
      (error: AxiosError<ApiError>) => {
        const message = error.response?.data?.detail || 'An error occurred'
        console.error('API Error:', message)
        return Promise.reject(error)
      }
    )
  }

  async get<T = any>(url: string, config = {}) {
    return this.client.get<T>(url, config)
  }

  async post<T = any>(url: string, data = {}, config = {}) {
    return this.client.post<T>(url, data, config)
  }

  async put<T = any>(url: string, data = {}, config = {}) {
    return this.client.put<T>(url, data, config)
  }

  async delete<T = any>(url: string, config = {}) {
    return this.client.delete<T>(url, config)
  }

  async patch<T = any>(url: string, data = {}, config = {}) {
    return this.client.patch<T>(url, data, config)
  }
}

export default new ApiClient()
