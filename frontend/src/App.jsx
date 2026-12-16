import { useState } from 'react'
import './App.css'

function App() {
  const [query, setQuery] = useState('')
  const [results, setResults] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  async function handleSearch(e) {
    e.preventDefault()
    if (!query.trim()) return

    setLoading(true)
    setError('')
    try {
      const res = await fetch(`/api/search/?q=${encodeURIComponent(query)}`)
      if (!res.ok) throw new Error(`Server error ${res.status}`)
      const data = await res.json()
      setResults(data.results)
    } catch (err) {
      setError(err.message)
      setResults([])
    } finally {
      setLoading(false)
    }
  }

  return (
    <main className="page">
      <h1>OmniFind</h1>
      <p className="tagline">Search MapleStone Bank documents by meaning</p>

      <form onSubmit={handleSearch} className="search-form">
        <input
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Ask a question, e.g. Can I wear jeans on Friday?"
        />
        <button type="submit" disabled={loading}>
          {loading ? 'Searching…' : 'Search'}
        </button>
      </form>

      {error && <p className="error">{error}</p>}

      <ul className="results">
        {results.map((r, i) => (
          <li key={`${r.file_url}-${i}`} className="result">
            <div className="result-head">
              <strong>{r.title}</strong>
              <span className="score">{r.score.toFixed(3)}</span>
            </div>
            <p>{r.text}</p>
            <a href={r.file_url} target="_blank" rel="noreferrer">Open document</a>
          </li>
        ))}
      </ul>
    </main>
  )
}

export default App