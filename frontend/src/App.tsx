import { useEffect, useState } from 'react'
import './App.css'

function App() {
  const [message, setMessage] = useState('Connecting to backend...')
  const [status, setStatus] = useState('loading')

  useEffect(() => {
    fetch('http://localhost:8000/health')
      .then(response => {
        if (!response.ok) {
          throw new Error('Backend request failed')
        }
        return response.json()
      })
      .then(data => {
        setMessage(data.message)
        setStatus('connected')
      })
      .catch(() => {
        setMessage('Could not connect to backend')
        setStatus('error')
      })
  }, [])

  return (
    <div style={{ padding: '40px', fontFamily: 'Arial' }}>
      <h1>AI-Powered E-commerce Platform</h1>

      <h2>Backend Connection Test</h2>

      <p>Status: {status}</p>
      <p>Message: {message}</p>
    </div>
  )
}

export default App