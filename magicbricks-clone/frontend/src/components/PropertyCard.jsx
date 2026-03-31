import { MapPin, Bed, IndianRupee, Home } from 'lucide-react'

export default function PropertyCard({ property }) {
  const formatPrice = (price) => {
    return new Intl.NumberFormat('en-IN', {
      style: 'currency',
      currency: 'INR',
      maximumFractionDigits: 0
    }).format(price)
  }

  return (
    <div className="property-card">
      <div className="card-img-wrapper">
        <span className="card-badge">For {property.listing_type}</span>
        <img src={property.image_url} alt={property.title} className="card-img" />
      </div>
      <div className="card-content">
        <div className="card-price">{formatPrice(property.price)}{property.listing_type === 'rent' ? '/mo' : ''}</div>
        <h3 className="card-title">{property.title}</h3>
        
        <div className="card-location">
          <MapPin size={16} />
          <span>{property.city}</span>
        </div>
        
        <p style={{fontSize: '0.9rem', color: 'var(--text-muted)', display: '-webkit-box', WebkitLineClamp: 2, WebkitBoxOrient: 'vertical', overflow: 'hidden'}}>{property.description}</p>
        
        <div className="card-features">
          <div className="feature">
            <Bed size={16} />
            <span>{property.bedrooms} Beds</span>
          </div>
          <div className="feature">
            <Home size={16} />
            <span style={{textTransform: 'capitalize'}}>{property.property_type}</span>
          </div>
        </div>
      </div>
    </div>
  )
}
