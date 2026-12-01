
import uuid

from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func

from atlas_api.database import Base


class DeploymentRequest(Base):
    __tablename__ = "deployment_requests"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    application = Column(String(255), nullable=False)
    runtime = Column(String(100), nullable=False)
    environment = Column(String(100), nullable=False)
    replicas = Column(Integer, nullable=False)
    cpu_request = Column(String(50), nullable=False)
    memory_request = Column(String(50), nullable=False)
    owner_email = Column(String(255), nullable=False)
    status = Column(
    String(50),
    nullable=False,
    default="accepted",
    index=True,
)
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
