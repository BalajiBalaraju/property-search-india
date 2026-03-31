import { useState } from 'react'
import { Search } from 'lucide-react'

export default function Hero({ onSearch, initialFilters }) {
  const [localFilters, setLocalFilters] = useState(initialFilters)

  const handleChange = (e) => {
    const { name, value } = e.target
    setLocalFilters(prev => ({ ...prev, [name]: value }))
  }

  const setListingType = (type) => {
    setLocalFilters(prev => ({ ...prev, listing_type: type }))
  }

  const handleSubmit = (e) => {
    e.preventDefault()
    onSearch(localFilters)
  }

  return (
    <section className="hero">
      <div className="hero-bg-shape bg-shape-1"></div>
      <div className="hero-bg-shape bg-shape-2"></div>
      
      <div className="hero-content">
        <h1 className="hero-title">Find Your Perfect Home</h1>
        <p className="hero-subtitle">Search properties to buy or rent in Bangalore and Mumbai</p>
        
        <form className="search-box" onSubmit={handleSubmit}>
          <div className="search-tabs">
            <button 
              type="button" 
              className={`tab-btn ${localFilters.listing_type === 'rent' ? 'active' : ''}`}
              onClick={() => setListingType('rent')}
            >
              Rent
            </button>
            <button 
              type="button" 
              className={`tab-btn ${localFilters.listing_type === 'buy' ? 'active' : ''}`}
              onClick={() => setListingType('buy')}
            >
              Buy
            </button>
          </div>
          
          <div className="search-inputs">
            <div className="input-group">
              <label className="input-label">Location</label>
              <select 
                className="custom-select" 
                name="city" 
                value={localFilters.city} 
                onChange={handleChange}
              >
                <option value="">Any City</option>
                <option value="Bangalore">Bangalore</option>
                <option value="Mumbai">Mumbai</option>
              </select>
            </div>
            
            <div className="input-group">
              <label className="input-label">Property Type</label>
              <select 
                className="custom-select" 
                name="property_type" 
                value={localFilters.property_type} 
                onChange={handleChange}
              >
                <option value="">Any Type</option>
                <option value="flat">Flat / Apartment</option>
                <option value="house">House / Villa</option>
              </select>
            </div>
            
            <div className="input-group">
              <label className="input-label">Min Budget (₹)</label>
              <input 
                type="number" 
                className="custom-input" 
                placeholder="e.g. 10000"
                name="min_budget"
                value={localFilters.min_budget}
                onChange={handleChange}
              />
            </div>

            <div className="input-group">
              <label className="input-label">Max Budget (₹)</label>
              <input 
                type="number" 
                className="custom-input" 
                placeholder="e.g. 50000"
                name="max_budget"
                value={localFilters.max_budget}
                onChange={handleChange}
              />
            </div>
            
            <button type="submit" className="btn-primary">
              <Search size={20} />
              Search
            </button>
          </div>
        </form>
      </div>
    </section>
  )
}
