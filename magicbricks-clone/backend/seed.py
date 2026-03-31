from database import SessionLocal, engine
import models

def seed_db():
    models.Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    
    if db.query(models.Property).count() > 0:
        print("Database already seeded")
        return

    properties = [
        {"title": "Spacious 2BHK in Indiranagar", "city": "Bangalore", "property_type": "flat", "listing_type": "rent", "price": 45000, "bedrooms": 2, "image_url": "https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?w=500&q=80", "description": "Beautiful flat in the heart of the city."},
        {"title": "Luxury 3BHK in Koramangala", "city": "Bangalore", "property_type": "flat", "listing_type": "rent", "price": 65000, "bedrooms": 3, "image_url": "https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?w=500&q=80", "description": "Modern amenities with park view."},
        {"title": "Cozy 1BHK in HSR Layout", "city": "Bangalore", "property_type": "flat", "listing_type": "rent", "price": 25000, "bedrooms": 1, "image_url": "https://images.unsplash.com/photo-1502672260266-1c1e5250base?w=500&q=80", "description": "Perfect for bachelors."},
        {"title": "Independent Villa in Whitefield", "city": "Bangalore", "property_type": "house", "listing_type": "rent", "price": 120000, "bedrooms": 4, "image_url": "https://images.unsplash.com/photo-1512917774080-9991f1c4c750?w=500&q=80", "description": "Gated community villa with private pool."},
        {"title": "Modern 2BHK in Bellandur", "city": "Bangalore", "property_type": "flat", "listing_type": "rent", "price": 40000, "bedrooms": 2, "image_url": "https://images.unsplash.com/photo-1502005097973-6a7082348e28?w=500&q=80", "description": "Close to tech parks."},
        {"title": "Premium 3BHK Apartment", "city": "Bangalore", "property_type": "flat", "listing_type": "buy", "price": 15000000, "bedrooms": 3, "image_url": "https://images.unsplash.com/photo-1493809842364-78817add7ffb?w=500&q=80", "description": "Under construction, possession next year."},
        {"title": "Beautiful Row House in Electronic City", "city": "Bangalore", "property_type": "house", "listing_type": "buy", "price": 22000000, "bedrooms": 4, "image_url": "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?w=500&q=80", "description": "Spacious house with a small garden."},
        {"title": "Affordable 2BHK in Yelahanka", "city": "Bangalore", "property_type": "flat", "listing_type": "buy", "price": 6500000, "bedrooms": 2, "image_url": "https://images.unsplash.com/photo-1628592102751-ba83b0314276?w=500&q=80", "description": "Ready to move in."},
        {"title": "Luxury Penthouse in Jayanagar", "city": "Bangalore", "property_type": "flat", "listing_type": "buy", "price": 45000000, "bedrooms": 4, "image_url": "https://images.unsplash.com/photo-1512918728675-ed5a9ecdebfd?w=500&q=80", "description": "Terrace garden and private lift."},
        {"title": "Standard 3BHK in Marathahalli", "city": "Bangalore", "property_type": "flat", "listing_type": "buy", "price": 9500000, "bedrooms": 3, "image_url": "https://images.unsplash.com/photo-1545324418-cc1a3fa10c00?w=500&q=80", "description": "Well ventilated, corner plot."},
        {"title": "Sea facing 2BHK in Bandra", "city": "Mumbai", "property_type": "flat", "listing_type": "rent", "price": 120000, "bedrooms": 2, "image_url": "https://images.unsplash.com/photo-1560185007-cde436f6d4d0?w=500&q=80", "description": "Unobstructed sea view."},
        {"title": "Spacious 3BHK in Andheri West", "city": "Mumbai", "property_type": "flat", "listing_type": "rent", "price": 85000, "bedrooms": 3, "image_url": "https://images.unsplash.com/photo-1554995207-c18c203602cb?w=500&q=80", "description": "Close to metro station."},
        {"title": "Cozy 1BHK in Powai", "city": "Mumbai", "property_type": "flat", "listing_type": "rent", "price": 45000, "bedrooms": 1, "image_url": "https://images.unsplash.com/photo-1494526585095-c41746248156?w=500&q=80", "description": "Lake view, gym, and pool."},
        {"title": "Bungalow in Juhu", "city": "Mumbai", "property_type": "house", "listing_type": "rent", "price": 350000, "bedrooms": 5, "image_url": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=500&q=80", "description": "Massive property with a huge lawn."},
        {"title": "Semi-furnished 2BHK in Borivali", "city": "Mumbai", "property_type": "flat", "listing_type": "rent", "price": 35000, "bedrooms": 2, "image_url": "https://images.unsplash.com/photo-1568605114967-8130f3a36994?w=500&q=80", "description": "Family-friendly neighborhood."},
        {"title": "Luxurious 4BHK in Worli", "city": "Mumbai", "property_type": "flat", "listing_type": "buy", "price": 85000000, "bedrooms": 4, "image_url": "https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?w=500&q=80", "description": "High rise with premium amenities."},
        {"title": "Spacious Villa in Goregaon", "city": "Mumbai", "property_type": "house", "listing_type": "buy", "price": 45000000, "bedrooms": 4, "image_url": "https://images.unsplash.com/photo-1600566753190-17f0baa2a6c3?w=500&q=80", "description": "A rare find in the city, private garden."},
        {"title": "Premium 2BHK in Malad", "city": "Mumbai", "property_type": "flat", "listing_type": "buy", "price": 18000000, "bedrooms": 2, "image_url": "https://images.unsplash.com/photo-1600573472550-8090b5e0745e?w=500&q=80", "description": "New construction, no brokerage."},
        {"title": "Elegant 3BHK in Colaba", "city": "Mumbai", "property_type": "flat", "listing_type": "buy", "price": 55000000, "bedrooms": 3, "image_url": "https://images.unsplash.com/photo-1600047509807-ba8f99d2cdde?w=500&q=80", "description": "Heritage building, fully restored."},
        {"title": "Compact 1BHK in Dadar", "city": "Mumbai", "property_type": "flat", "listing_type": "buy", "price": 12000000, "bedrooms": 1, "image_url": "https://images.unsplash.com/photo-1522771731478-44fb10e9f345?w=500&q=80", "description": "Centrally located, perfect investment."}
    ]

    for prop_data in properties:
        prop = models.Property(**prop_data)
        db.add(prop)
    
    db.commit()
    db.close()
    print("Database seeded with 20 properties")

if __name__ == "__main__":
    seed_db()
