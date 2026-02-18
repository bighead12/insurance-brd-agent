import { useState } from 'react'
import { Link } from 'react-router-dom'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { projectService } from '../services/api'
import { Project, InsuranceType } from '../types'

const INSURANCE_TYPES: { value: InsuranceType; label: string }[] = [
  { value: 'property_casualty', label: 'Property & Casualty' },
  { value: 'life', label: 'Life Insurance' },
  { value: 'health', label: 'Health Insurance' },
  { value: 'commercial', label: 'Commercial Insurance' },
]

export default function Dashboard() {
  const queryClient = useQueryClient()
  const [showModal, setShowModal] = useState(false)
  const [newProject, setNewProject] = useState({
    name: '',
    description: '',
    insurance_type: 'property_casualty' as InsuranceType,
  })

  const { data: projects = [], isLoading } = useQuery({
    queryKey: ['projects'],
    queryFn: projectService.list,
  })

  const createMutation = useMutation({
    mutationFn: projectService.create,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['projects'] })
      setShowModal(false)
      setNewProject({ name: '', description: '', insurance_type: 'property_casualty' })
    },
  })

  const handleCreate = (e: React.FormEvent) => {
    e.preventDefault()
    createMutation.mutate(newProject)
  }

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'completed': return '#28a745'
      case 'in_progress': return '#ffc107'
      default: return '#6c757d'
    }
  }

  return (
    <div className="container">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '20px' }}>
        <h1>My Projects</h1>
        <button className="btn btn-primary" onClick={() => setShowModal(true)}>
          + New Project
        </button>
      </div>

      {isLoading ? (
        <p>Loading...</p>
      ) : projects.length === 0 ? (
        <div className="card" style={{ textAlign: 'center', padding: '40px' }}>
          <p>No projects yet. Create your first project to get started.</p>
        </div>
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(300px, 1fr))', gap: '20px' }}>
          {projects.map((project: Project) => (
            <Link
              key={project.id}
              to={`/project/${project.id}`}
              style={{ textDecoration: 'none', color: 'inherit' }}
            >
              <div className="card" style={{ cursor: 'pointer', transition: 'box-shadow 0.2s' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'start' }}>
                  <h3>{project.name}</h3>
                  <span style={{
                    padding: '4px 8px',
                    borderRadius: '4px',
                    fontSize: '12px',
                    backgroundColor: getStatusColor(project.status),
                    color: 'white',
                  }}>
                    {project.status.replace('_', ' ')}
                  </span>
                </div>
                <p style={{ color: '#666', marginTop: '10px' }}>
                  {project.description || 'No description'}
                </p>
                <div style={{ marginTop: '15px', display: 'flex', gap: '10px' }}>
                  <span style={{ fontSize: '12px', color: '#999' }}>
                    {INSURANCE_TYPES.find(t => t.value === project.insurance_type)?.label}
                  </span>
                </div>
              </div>
            </Link>
          ))}
        </div>
      )}

      {showModal && (
        <div style={{
          position: 'fixed',
          top: 0,
          left: 0,
          right: 0,
          bottom: 0,
          backgroundColor: 'rgba(0,0,0,0.5)',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
        }}>
          <div className="card" style={{ width: '500px', margin: 0 }}>
            <h2>Create New Project</h2>
            <form onSubmit={handleCreate}>
              <div className="form-group">
                <label>Project Name</label>
                <input
                  type="text"
                  className="input"
                  value={newProject.name}
                  onChange={(e) => setNewProject({ ...newProject, name: e.target.value })}
                  required
                />
              </div>
              <div className="form-group">
                <label>Description</label>
                <textarea
                  className="input"
                  rows={3}
                  value={newProject.description}
                  onChange={(e) => setNewProject({ ...newProject, description: e.target.value })}
                />
              </div>
              <div className="form-group">
                <label>Insurance Type</label>
                <select
                  className="input"
                  value={newProject.insurance_type}
                  onChange={(e) => setNewProject({ ...newProject, insurance_type: e.target.value as InsuranceType })}
                >
                  {INSURANCE_TYPES.map((type) => (
                    <option key={type.value} value={type.value}>
                      {type.label}
                    </option>
                  ))}
                </select>
              </div>
              <div style={{ display: 'flex', gap: '10px', justifyContent: 'flex-end' }}>
                <button type="button" className="btn btn-secondary" onClick={() => setShowModal(false)}>
                  Cancel
                </button>
                <button type="submit" className="btn btn-primary" disabled={createMutation.isPending}>
                  {createMutation.isPending ? 'Creating...' : 'Create Project'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  )
}
