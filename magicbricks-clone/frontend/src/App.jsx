import { useState, useEffect } from 'react'
import { Home } from 'lucide-react'
import Hero from './components/Hero'
import PropertyList from './components/PropertyList'

function App() {
  const [properties, setProperties] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)
  
  const [filters, setFilters] = useState({
    city: '',
    listing_type: 'rent',
    property_type: '',
    min_budget: '',
    max_budget: ''
  })

  // In a real app we would use an env variable for API URL
  const API_URL = 'http://localhost:8000'

  const fetchProperties = async (currentFilters) => {
    setLoading(true)
    setError(null)
    try {
      // Build query string
      const params = new URLSearchParams()
      if (currentFilters.city) params.append('city', currentFilters.city)
      if (currentFilters.listing_type) params.append('listing_type', currentFilters.listing_type)
      if (currentFilters.property_type) params.append('property_type', currentFilters.property_type)
      if (currentFilters.min_budget) params.append('min_budget', currentFilters.min_budget)
      if (currentFilters.max_budget) params.append('max_budget', currentFilters.max_budget)

      const url = `${API_URL}/properties?${params.toString()}`
      const response = await fetch(url)
      
      if (!response.ok) throw new Error('Failed to fetch properties')
      
      const data = await response.json()
      setProperties(data)
    } catch (err) {
      setError(err.message)
      // If fetching fails entirely (e.g. backend not running), set properties to empty so we don't crash
      setProperties([])
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchProperties(filters)
  }, []) // Initial fetch

  const handleSearch = (newFilters) => {
    setFilters(newFilters)
    fetchProperties(newFilters)
  }

  return (
    <>
      <nav className="navbar">
        <div className="logo">
          <Home size={28} />
          <span>MagicHomes</span>
        </div>
        <div style={{fontWeight: 500, cursor: 'pointer'}}>Login / Signup</div>
      </nav>

      <main>
        <Hero onSearch={handleSearch} initialFilters={filters} />
        
        <section className="properties-section">
          <div className="section-head">
            <h2 className="section-title">
              {filters.city ? `Properties in ${filters.city}` : 'Featured Properties'}
            </h2>
            <div style={{color: 'var(--text-muted)'}}>
              Showing {properties.length} results
            </div>
          </div>
          
          <PropertyList properties={properties} loading={loading} error={error} />
        </section>
      </main>
    </>
  )
}

export default App
