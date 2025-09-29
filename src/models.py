from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, Integer, ForeignKey, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = "usuario"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean(), nullable=False)
    fecha_suscripción: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    favoritos_planetas: Mapped[list["FavoritoPlaneta"]] = relationship(back_populates="usuario")
    favoritos_personajes: Mapped[list["FavoritoPersonaje"]] = relationship(back_populates="usuario")


   
class Planeta(db.Model):
    __tablename__ = "planeta"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    clima: Mapped[str] = mapped_column(String(50))
    poblacion: Mapped[int] = mapped_column(Integer)
    terreno: Mapped[str] = mapped_column(String(50))
    diametro: Mapped[int] = mapped_column(Integer)

    personajes: Mapped[list["Personaje"]] = relationship(back_populates="planeta")
    favoritos: Mapped[list["FavoritoPlaneta"]] = relationship(back_populates="planeta")


class Personaje(db.Model):
    __tablename__ = "personaje"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    altura: Mapped[int] = mapped_column(Integer)
    peso: Mapped[int] = mapped_column(Integer)
    color_cabello: Mapped[str] = mapped_column(String(30))
    color_piel: Mapped[str] = mapped_column(String(30))
    color_ojos: Mapped[str] = mapped_column(String(30))
    fecha_nacimiento: Mapped[str] = mapped_column(String(20))
    genero: Mapped[str] = mapped_column(String(20))

    planeta_id: Mapped[int] = mapped_column(ForeignKey("planeta.id"))
    planeta: Mapped["Planeta"] = relationship(back_populates="personajes")

    favoritos: Mapped[list["FavoritoPersonaje"]] = relationship(back_populates="personaje")


class FavoritoPlaneta(db.Model):
    __tablename__ = "favorito_planeta"

    id: Mapped[int] = mapped_column(primary_key=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuario.id"))
    planeta_id: Mapped[int] = mapped_column(ForeignKey("planeta.id"))

    usuario: Mapped["Usuario"] = relationship(back_populates="favoritos_planetas")
    planeta: Mapped["Planeta"] = relationship(back_populates="favoritos")



class FavoritoPersonaje(db.Model):
    __tablename__ = "favorito_personaje"

    id: Mapped[int] = mapped_column(primary_key=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuario.id"))
    personaje_id: Mapped[int] = mapped_column(ForeignKey("personaje.id"))

    usuario: Mapped["Usuario"] = relationship(back_populates="favoritos_personajes")
    personaje: Mapped["Personaje"] = relationship(back_populates="favoritos")