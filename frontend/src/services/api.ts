import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
})

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

export const authService = {
  login: async (username: string, password: string) => {
    const formData = new FormData()
    formData.append('username', username)
    formData.append('password', password)
    const response = await api.post('/auth/login', formData)
    return response.data
  },
  
  register: async (data: { email: string; username: string; password: string; full_name?: string }) => {
    const response = await api.post('/auth/register', data)
    return response.data
  },
  
  getMe: async () => {
    const response = await api.get('/auth/me')
    return response.data
  },
}

export const projectService = {
  list: async () => {
    const response = await api.get('/projects')
    return response.data
  },
  
  get: async (id: string) => {
    const response = await api.get(`/projects/${id}`)
    return response.data
  },
  
  create: async (data: { name: string; description?: string; insurance_type: string }) => {
    const response = await api.post('/projects', data)
    return response.data
  },
  
  update: async (id: string, data: { name?: string; description?: string; status?: string }) => {
    const response = await api.patch(`/projects/${id}`, data)
    return response.data
  },
  
  delete: async (id: string) => {
    const response = await api.delete(`/projects/${id}`)
    return response.data
  },
  
  uploadDocument: async (projectId: string, file: File) => {
    const formData = new FormData()
    formData.append('file', file)
    const response = await api.post(`/projects/${projectId}/upload`, formData)
    return response.data
  },
  
  listDocuments: async (projectId: string) => {
    const response = await api.get(`/projects/${projectId}/documents`)
    return response.data
  },
}

export const brdService = {
  generate: async (projectId: string, templateType: string) => {
    const response = await api.post(`/projects/${projectId}/generate-brd`, {
      template_type: templateType,
    })
    return response.data
  },
  
  list: async (projectId: string) => {
    const response = await api.get(`/projects/${projectId}/brd`)
    return response.data
  },
  
  get: async (projectId: string, brdId: string) => {
    const response = await api.get(`/projects/${projectId}/brd/${brdId}`)
    return response.data
  },
}

export const qaService = {
  startSession: async (projectId: string) => {
    const response = await api.post(`/projects/${projectId}/qa-session`)
    return response.data
  },
  
  getMessages: async (projectId: string) => {
    const response = await api.get(`/projects/${projectId}/qa-session/messages`)
    return response.data
  },
  
  sendMessage: async (projectId: string, content: string) => {
    const response = await api.post(`/projects/${projectId}/qa-session/messages`, {
      content,
    })
    return response.data
  },
}

export default api
