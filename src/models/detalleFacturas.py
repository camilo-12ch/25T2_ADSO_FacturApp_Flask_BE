from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from src.models import Base, session
from src.models.facturas import Facturas

class DetalleFacturas(Base):
    __tablename__ = 'detalle_facturas'

    id = Column(Integer, primary_key=True)
    factura_id = Column(Integer, ForeignKey('facturas.id'), nullable=False)
    producto_id = Column(Integer, ForeignKey('productos.id'), nullable=False)
    cantidad = Column(Integer, nullable=False)
    precio_unitario = Column(Integer, nullable=False)
    total = Column(Integer, nullable=False)

    factura = relationship("Facturas")

    def __init__(self, factura_id, producto_id, cantidad, precio_unitario):
        self.factura_id = factura_id
        self.producto_id = producto_id
        self.cantidad = cantidad
        self.precio_unitario = precio_unitario

    def save(self):
        session.add(self)
        session.commit()

    def get():
        detalles = session.query(DetalleFacturas).all()
        return detalles
    
    def get_by_id(id):
        detalle = session.query(DetalleFacturas).filter_by(id=id).first()
        return detalle

    def delete(self):
        session.delete(self)
        session.commit()