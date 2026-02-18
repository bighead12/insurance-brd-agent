import { useState } from 'react'
import { useParams, Link } from 'react-router-dom'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { projectService, brdService, qaService } from '../services/api'
import { Project, Document, BRDOutput, ChatMessage } from '../types'

const TEMPLATES = [
  { value: 'claims', label: 'Claims Processing' },
  { value: 'underwriting', label: 'Underwriting' },
  { value: 'billing', label: 'Billing & Collections' },
  { value: 'policy_admin', label: 'Policy Administration' },
  { value: 'agent_portal', label: 'Agent Portal' },
]

export default function Project() {
  const { id } = useParams<{ id: string }>()
  const queryClient = useQueryClient()
  const [activeTab, setActiveTab] = useState<'overview' | 'documents' | 'qa' | 'brd'>('overview')
  const [selectedTemplate, setSelectedTemplate] = useState('claims')
  const [qaMessage, setQaMessage] = useState('')

  const { data: project, isLoading: projectLoading } = useQuery({
    queryKey: ['project', id],
    queryFn: () => projectService.get(id!),
    enabled: !!id,
  })

  const { data: documents = [] } = useQuery({
    queryKey: ['documents', id],
    queryFn: () => projectService.listDocuments(id!),
    enabled: !!id && activeTab === 'documents',
  })

  const { data: brds = [] } = useQuery({
    queryKey: ['brds', id],
    queryFn: () => brdService.list(id!),
    enabled: !!id && activeTab === 'brd',
  })

  const { data: messages = [] } = useQuery({
    queryKey: ['qa-messages', id],
    queryFn: () => qaService.getMessages(id!),
    enabled: !!id && activeTab === 'qa',
  })

  const uploadMutation = useMutation({
    mutationFn: (file: File) => projectService.uploadDocument(id!, file),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['documents', id] })
    },
  })

  const generateMutation = useMutation({
    mutationFn: () => brdService.generate(id!, selectedTemplate),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['brds', id] })
      setActiveTab('brd')
    },
  })

  const startSessionMutation = useMutation({
    mutationFn: () => qaService.startSession(id!),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['qa-messages', id] })
    },
  })

  const sendMessageMutation = useMutation({
    mutationFn: (content: string) => qaService.sendMessage(id!, content),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['qa-messages', id] })
      setQaMessage('')
    },
  })

  const handleFileUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0]
    if (file) {
      uploadMutation.mutate(file)
    }
  }

  const handleSendMessage = (e: React.FormEvent) => {
    e.preventDefault()
    if (qaMessage.trim()) {
      sendMessageMutation.mutate(qaMessage)
    }
  }

  if (projectLoading) return <div>Loading...</div>
  if (!project) return <div>Project not found</div>

  return (
    <div className="container">
      <Link to="/" style={{ color: '#007bff', textDecoration: 'none' }}>← Back to Projects</Link>
      
      <div style={{ marginTop: '20px' }}>
        <h1>{project.name}</h1>
        <p style={{ color: '#666' }}>{project.description || 'No description'}</p>
      </div>

      <div style={{ display: 'flex', gap: '10px', marginTop: '20px', borderBottom: '1px solid #ddd' }}>
        {(['overview', 'documents', 'qa', 'brd'] as const).map((tab) => (
          <button
            key={tab}
            onClick={() => setActiveTab(tab)}
            style={{
              padding: '10px 20px',
              background: 'none',
              border: 'none',
              borderBottom: activeTab === tab ? '2px solid #007bff' : '2px solid transparent',
              cursor: 'pointer',
              fontWeight: activeTab === tab ? 'bold' : 'normal',
            }}
          >
            {tab.charAt(0).toUpperCase() + tab.slice(1)}
          </button>
        ))}
      </div>

      <div style={{ marginTop: '20px' }}>
        {activeTab === 'overview' && (
          <div className="card">
            <h3>Project Details</h3>
            <p><strong>Insurance Type:</strong> {project.insurance_type}</p>
            <p><strong>Status:</strong> {project.status}</p>
            <p><strong>Created:</strong> {new Date(project.created_at).toLocaleDateString()}</p>
            
            <div style={{ marginTop: '20px' }}>
              <h4>Quick Actions</h4>
              <div style={{ display: 'flex', gap: '10px', marginTop: '10px' }}>
                <button className="btn btn-primary" onClick={() => setActiveTab('documents')}>
                  Upload Documents
                </button>
                <button className="btn btn-primary" onClick={() => setActiveTab('qa')}>
                  Start Q&A Session
                </button>
              </div>
            </div>
          </div>
        )}

        {activeTab === 'documents' && (
          <div className="card">
            <h3>Documents</h3>
            <div style={{ marginBottom: '20px' }}>
              <label className="btn btn-primary" style={{ display: 'inline-block', cursor: 'pointer' }}>
                Upload Document
                <input
                  type="file"
                  style={{ display: 'none' }}
                  onChange={handleFileUpload}
                  accept=".txt,.md,.docx,.pdf,.xlsx"
                />
              </label>
              {uploadMutation.isPending && <span style={{ marginLeft: '10px' }}>Uploading...</span>}
            </div>
            
            {documents.length === 0 ? (
              <p>No documents uploaded yet.</p>
            ) : (
              <ul>
                {(documents as Document[]).map((doc) => (
                  <li key={doc.id} style={{ padding: '10px', borderBottom: '1px solid #eee' }}>
                    {doc.filename} - {new Date(doc.uploaded_at).toLocaleDateString()}
                  </li>
                ))}
              </ul>
            )}
          </div>
        )}

        {activeTab === 'qa' && (
          <div className="card">
            <h3>Interactive Q&A Session</h3>
            <button
              className="btn btn-primary"
              onClick={() => startSessionMutation.mutate()}
              style={{ marginBottom: '20px' }}
            >
              Start New Session
            </button>
            
            <div style={{
              border: '1px solid #ddd',
              borderRadius: '4px',
              height: '400px',
              overflowY: 'auto',
              padding: '10px',
              marginBottom: '10px',
              backgroundColor: '#f9f9f9',
            }}>
              {(messages as ChatMessage[]).map((msg) => (
                <div
                  key={msg.id}
                  style={{
                    textAlign: msg.role === 'user' ? 'right' : 'left',
                    marginBottom: '10px',
                  }}
                >
                  <span
                    style={{
                      display: 'inline-block',
                      padding: '10px',
                      borderRadius: '8px',
                      backgroundColor: msg.role === 'user' ? '#007bff' : '#fff',
                      color: msg.role === 'user' ? '#fff' : '#000',
                      border: '1px solid #ddd',
                      maxWidth: '70%',
                    }}
                  >
                    {msg.content}
                  </span>
                </div>
              ))}
            </div>
            
            <form onSubmit={handleSendMessage} style={{ display: 'flex', gap: '10px' }}>
              <input
                type="text"
                className="input"
                value={qaMessage}
                onChange={(e) => setQaMessage(e.target.value)}
                placeholder="Ask about your requirements..."
              />
              <button type="submit" className="btn btn-primary" disabled={sendMessageMutation.isPending}>
                Send
              </button>
            </form>
          </div>
        )}

        {activeTab === 'brd' && (
          <div className="card">
            <h3>Generate BRD</h3>
            <div className="form-group">
              <label>Select Template</label>
              <select
                className="input"
                value={selectedTemplate}
                onChange={(e) => setSelectedTemplate(e.target.value)}
              >
                {TEMPLATES.map((t) => (
                  <option key={t.value} value={t.value}>{t.label}</option>
                ))}
              </select>
            </div>
            <button
              className="btn btn-primary"
              onClick={() => generateMutation.mutate()}
              disabled={generateMutation.isPending}
            >
              {generateMutation.isPending ? 'Generating...' : 'Generate BRD'}
            </button>

            <div style={{ marginTop: '30px' }}>
              <h4>Generated BRDs</h4>
              {(brds as BRDOutput[]).length === 0 ? (
                <p>No BRDs generated yet.</p>
              ) : (
                <div>
                  {(brds as BRDOutput[]).map((brd) => (
                    <div key={brd.id} style={{ padding: '15px', border: '1px solid #ddd', marginTop: '10px', borderRadius: '4px' }}>
                      <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                        <strong>{TEMPLATES.find(t => t.value === brd.template_type)?.label}</strong>
                        <span>{new Date(brd.generated_at).toLocaleDateString()}</span>
                      </div>
                      <pre style={{
                        marginTop: '10px',
                        whiteSpace: 'pre-wrap',
                        maxHeight: '300px',
                        overflow: 'auto',
                        backgroundColor: '#f5f5f5',
                        padding: '10px',
                        fontSize: '12px',
                      }}>
                        {brd.markdown_content}
                      </pre>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  )
}
