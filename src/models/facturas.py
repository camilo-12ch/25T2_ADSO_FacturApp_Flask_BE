#aqui impotamos las librerias necesarias para crear la tabla de facturas, ademas de las relaciones con clientes y usuarios

from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from src.models import Base, session
import datetime

class Facturas(Base):
    __tablename__ = 'facturas'

    id = Column(Integer, primary_key=True)
    cliente_id = Column(Integer, ForeignKey('clientes.id'), nullable=False)
    usuario_id = Column(Integer, ForeignKey('usuarios.id'), nullable=False)
    fecha = Column(DateTime, default=datetime.datetime.utcnow)

    cliente = relationship("Clientes")
    usuario = relationship("Usuarios")

    def __init__(self, cliente_id, usuario_id):
        self.cliente_id = cliente_id
        self.usuario_id = usuario_id

    def save(self):
        session.add(self)
        session.commit()

    def get():
        facturas = session.query(Facturas).all()
        return facturas
    
    def get_by_id(id):
        factura = session.query(Facturas).filter_by(id=id).first()
        return factura

    def delete(self):
        session.delete(self)
        session.commit()