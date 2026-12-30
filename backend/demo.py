import sys
import os

from database.db_manager import engine, Base, SessionLocal, save_country_data, save_major_score, save_marketing_plan, save_lead
from database.models import Country, MajorScore, MarketingPlan, Lead, Conversation

def populate_db():
    print("Populating database with demo data...")
    # Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    # Countries: Nigeria, India, Brazil
    countries = [
        {"iso_code": "NG", "name": "Nigeria", "region": "Africa", "youth_population": 100000000, "gdp_growth_rate": 2.5},
        {"iso_code": "IN", "name": "India", "region": "Asia", "youth_population": 400000000, "gdp_growth_rate": 6.5},
        {"iso_code": "BR", "name": "Brazil", "region": "South America", "youth_population": 50000000, "gdp_growth_rate": 1.5},
    ]
    
    for c in countries:
        save_country_data(db, c)
        
    ng = db.query(Country).filter_by(iso_code="NG").first()
    in_ = db.query(Country).filter_by(iso_code="IN").first()
    br = db.query(Country).filter_by(iso_code="BR").first()
    
    # Major scores
    save_major_score(db, ng.id, "Information Technology", 85.0)
    save_major_score(db, in_.id, "Information Technology", 95.0)
    save_major_score(db, br.id, "International Business", 78.0)
    
    # Marketing Plans
    save_marketing_plan(db, ng.id, {
        "digital_ad_copy": "Study IT in Finland! Join XAMK today. Fully taught in English, affordable tuition fees, and a path to European career.",
        "radio_script": "Naija youths, want to study abroad? XAMK Finland offers top IT degrees. Start your European dream today! No stress, just success.",
        "sms_sequence": "1/3: Want to study in Finland? Reply YES. 2/3: XAMK offers affordable tuition and scholarships! 3/3: Apply now at studyinfo.fi.",
        "partnership_proposal": "Proposal for Lagos Embassy: Partnership for seamless student visa processing."
    })
    
    save_marketing_plan(db, in_.id, {
        "digital_ad_copy": "Advance your Tech Career in Finland at XAMK. Top tier education and vibrant student life.",
        "radio_script": "Calling all engineering graduates! XAMK in Finland is the place to be. Apply for our Master's programs today.",
        "sms_sequence": "1/3: Tech studies in Europe? 2/3: Apply to XAMK for world-class education. 3/3: Join our webinar this Friday.",
        "partnership_proposal": "Proposal for New Delhi Embassy: Joint tech-education seminar."
    })
    
    save_marketing_plan(db, br.id, {
        "digital_ad_copy": "Estude negócios internacionais na Finlândia! O XAMK oferece programas incríveis em inglês.",
        "radio_script": "Quer estudar na Europa com alta qualidade de vida? XAMK Finlândia é o seu destino.",
        "sms_sequence": "1/3: Estudar na Finlândia? 2/3: XAMK oferece bolsas de até 50%. 3/3: Inscreva-se já!",
        "partnership_proposal": "Proposal for Brasilia Embassy: Cultural exchange and education fair."
    })
    
    # Leads
    save_lead(db, {"name": "Oluwaseun Adebayo", "email": "oluwa@example.com", "phone": "+2341234567890", "country_id": ng.id, "sentiment_score": 0.8, "status": "Applied"})
    save_lead(db, {"name": "Priya Sharma", "email": "priya@example.com", "phone": "+919876543210", "country_id": in_.id, "sentiment_score": 0.9, "status": "Contacted"})
    save_lead(db, {"name": "Lucas Silva", "email": "lucas@example.com", "phone": "+5511987654321", "country_id": br.id, "sentiment_score": 0.6, "status": "New"})
    
    db.close()
    print("Demo data populated successfully!")

if __name__ == "__main__":
    populate_db()
