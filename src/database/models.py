from sqlalchemy import (
    create_engine, Column, Integer, String, Float, BLOB, 
    DateTime, JSON, ForeignKey, Table, Text, Index
)
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

# Association table for image tags
image_tags = Table(
    'image_tags',
    Base.metadata,
    Column('image_id', Integer, ForeignKey('images.id'), primary_key=True),
    Column('tag', String, primary_key=True)
)

class Directory(Base):
    __tablename__ = 'directories'

    id = Column(Integer, primary_key=True)
    source_path = Column(String, nullable=False)
    mirror_path = Column(String, nullable=False)
    status = Column(String, default='pending')
    last_processed = Column(DateTime)
    last_error = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    images = relationship("Image", back_populates="directory")
    
    __table_args__ = (
        Index('idx_directory_paths', 'source_path', 'mirror_path'),
    )

    def __repr__(self):
        return f"<Directory(source_path='{self.source_path}', status='{self.status}')>"

class ImageGroup(Base):
    __tablename__ = 'image_groups'

    id = Column(Integer, primary_key=True)
    name = Column(String)
    best_image_id = Column(Integer, ForeignKey('images.id'))
    similarity_threshold = Column(Float)  # Threshold used for grouping
    group_type = Column(String)  # e.g., 'burst', 'similar_scene', 'duplicate'
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    images = relationship("Image", back_populates="group", foreign_keys=['Image.group_id'])
    best_image = relationship("Image", foreign_keys=[best_image_id])

    def __repr__(self):
        return f"<ImageGroup(id={self.id}, name='{self.name}', type='{self.group_type}')>"

class Image(Base):
    __tablename__ = 'images'

    id = Column(Integer, primary_key=True)
    file_path = Column(String, nullable=False, unique=True)
    file_name = Column(String, nullable=False)
    relative_path = Column(String, nullable=False)
    original_path = Column(String)
    perceptual_hash = Column(String, index=True)
    quality_score = Column(Float, index=True)
    sharpness_score = Column(Float)
    embedding = Column(BLOB)
    group_id = Column(Integer, ForeignKey('image_groups.id'), index=True)
    directory_id = Column(Integer, ForeignKey('directories.id'), index=True)
    status = Column(String, default='unprocessed', index=True)
    capture_time = Column(DateTime, index=True)
    metadata_exif = Column(JSON)
    file_size = Column(Integer)  # in bytes
    dimensions = Column(String)  # stored as "width,height"
    processing_errors = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    directory = relationship("Directory", back_populates="images")
    group = relationship("ImageGroup", back_populates="images", foreign_keys="group_id")
    tags = relationship("Tag", secondary=image_tags, backref="images")

    __table_args__ = (
        Index('idx_image_search', 'quality_score', 'status', 'capture_time'),
    )

    def __repr__(self):
        return f"<Image(id={self.id}, file_name='{self.file_name}', status='{self.status}')>"

class Tag(Base):
    __tablename__ = 'tags'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False, unique=True)
    description = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Tag(name='{self.name}')>"
