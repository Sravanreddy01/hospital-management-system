"""
Medicine Model
Represents a medicine in the hospital pharmacy inventory.
"""

from app.extensions import db
from datetime import datetime


class Medicine(db.Model):
    """Medicine model for pharmacy inventory management"""
    
    __tablename__ = 'medicines'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    # Medicine details
    name = db.Column(db.String(100), nullable=False, index=True)
    generic_name = db.Column(db.String(100), nullable=True)
    manufacturer = db.Column(db.String(100), nullable=True)
    description = db.Column(db.Text, nullable=True)
    dosage_form = db.Column(db.String(50), nullable=True)  # tablet, capsule, syrup, injection, etc.
    strength = db.Column(db.String(50), nullable=True)  # 500mg, 10ml, etc.
    
    # Inventory details
    sku = db.Column(db.String(50), unique=True, nullable=False, index=True)
    batch_number = db.Column(db.String(50), nullable=True)
    quantity_in_stock = db.Column(db.Integer, default=0, nullable=False)
    reorder_level = db.Column(db.Integer, default=10, nullable=False)
    unit_price = db.Column(db.Numeric(10, 2), nullable=False)
    
    # Expiry and supplier information
    expiry_date = db.Column(db.Date, nullable=True)
    supplier = db.Column(db.String(100), nullable=True)
    supplier_contact = db.Column(db.String(100), nullable=True)
    
    # Status
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    
    # Timestamps
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    prescriptions = db.relationship('Prescription', backref='medicine', cascade='all, delete-orphan')
    
    def __init__(self, name, sku, unit_price, generic_name=None, manufacturer=None, description=None,
                 dosage_form=None, strength=None, batch_number=None, quantity_in_stock=0,
                 reorder_level=10, expiry_date=None, supplier=None, supplier_contact=None):
        self.name = name
        self.generic_name = generic_name
        self.manufacturer = manufacturer
        self.description = description
        self.dosage_form = dosage_form
        self.strength = strength
        self.sku = sku
        self.batch_number = batch_number
        self.quantity_in_stock = quantity_in_stock
        self.reorder_level = reorder_level
        self.unit_price = unit_price
        self.expiry_date = expiry_date
        self.supplier = supplier
        self.supplier_contact = supplier_contact
    
    def to_dict(self):
        """Convert medicine object to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'generic_name': self.generic_name,
            'manufacturer': self.manufacturer,
            'description': self.description,
            'dosage_form': self.dosage_form,
            'strength': self.strength,
            'sku': self.sku,
            'batch_number': self.batch_number,
            'quantity_in_stock': self.quantity_in_stock,
            'reorder_level': self.reorder_level,
            'unit_price': float(self.unit_price),
            'expiry_date': self.expiry_date.isoformat() if self.expiry_date else None,
            'supplier': self.supplier,
            'supplier_contact': self.supplier_contact,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def is_low_stock(self):
        """Check if medicine is below reorder level"""
        return self.quantity_in_stock <= self.reorder_level
    
    def is_expired(self):
        """Check if medicine is expired"""
        if self.expiry_date:
            from datetime import date
            return self.expiry_date < date.today()
        return False
    
    def __repr__(self):
        return f'<Medicine {self.name}>'