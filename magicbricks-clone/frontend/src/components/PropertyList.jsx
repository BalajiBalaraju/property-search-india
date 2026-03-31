import PropertyCard from './PropertyCard'

export default function PropertyList({ properties, loading, error }) {
  if (error) {
    return (
      <div className="error-state">
        <h2>Connection Error</h2>
        <p>{error}</p>
        <p style={{marginTop: '1rem', fontSize: '0.9rem'}}>Please ensure the FastAPI backend is running on http://localhost:8000</p>
      </div>
    )
  }

  if (loading) {
    return (
      <div className="loader-container">
        <div className="spinner"></div>
      </div>
    )
  }

  if (properties.length === 0) {
    return (
      <div className="empty-state">
        <h3>No properties found!</h3>
        <p style={{color: 'var(--text-muted)', marginTop: '0.5rem'}}>Try adjusting your filters or search criteria.</p>
      </div>
    )
  }

  return (
    <div className="property-grid">
      {properties.map(property => (
        <PropertyCard key={property.id} property={property} />
      ))}
    </div>
  )
}
