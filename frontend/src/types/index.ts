export interface User {
  id: string
  email: string
  username: string
  full_name?: string
  is_active: boolean
  auth_provider: string
  created_at: string
}

export interface Project {
  id: string
  name: string
  description?: string
  insurance_type: InsuranceType
  status: ProjectStatus
  owner_id: string
  created_at: string
  updated_at: string
}

export type InsuranceType = 'property_casualty' | 'life' | 'health' | 'commercial'
export type ProjectStatus = 'draft' | 'in_progress' | 'completed'

export interface Document {
  id: string
  project_id: string
  source_type: string
  filename?: string
  s3_key?: string
  uploaded_at: string
}

export interface ChatMessage {
  id: string
  project_id: string
  user_id: string
  role: string
  content: string
  created_at: string
}

export interface BRDOutput {
  id: string
  project_id: string
  template_type: string
  markdown_content: string
  generated_at: string
  version: string
}

export interface Token {
  access_token: string
  token_type: string
}
