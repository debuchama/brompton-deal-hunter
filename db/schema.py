from sqlalchemy import Column, String, Boolean, Numeric, Integer, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import declarative_base
import uuid
from datetime import datetime

Base = declarative_base()

class Listing(Base):
    __tablename__ = 'listings'
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    platform = Column(String, nullable=False)
    platform_id = Column(String, unique=True, nullable=False)
    url = Column(String, nullable=False)
    title = Column(String, nullable=False)
    description = Column(String)
    raw_price = Column(Numeric)
    images = Column(JSONB) # 高解像度画像URLの配列
    seller_id = Column(String, ForeignKey('sellers.id'))
    listed_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)

class AnalysisResult(Base):
    __tablename__ = 'analysis_results'
    
    listing_id = Column(UUID(as_uuid=True), ForeignKey('listings.id'), primary_key=True)
    is_brompton = Column(Boolean)
    model_type = Column(String)
    estimated_year = Column(String)
    is_genuine = Column(Boolean)
    serial_number = Column(String)
    condition_score = Column(Numeric)
    detected_parts = Column(JSONB)
    market_price = Column(Numeric)
    deal_score = Column(Numeric)
    buy_score = Column(Numeric)
    decision_label = Column(String)

class Seller(Base):
    __tablename__ = 'sellers'
    
    id = Column(String, primary_key=True)
    platform = Column(String, primary_key=True)
    seller_name = Column(String)
    skill_score = Column(Numeric)
    total_transactions = Column(Integer)
