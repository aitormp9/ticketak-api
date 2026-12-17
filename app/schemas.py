"""Pydantic eskemak: sarrera eta irteerako datuak balidatzeko."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator

from .models import TicketPriority, TicketStatus


def normalize_tag(tag: str) -> str:
    """Etiqueta bat bilaketarako eta gordetzeko forma kanonikoan utzi."""
    return tag.strip().lower()


def normalize_tags(tags: list[str]) -> list[str]:
    """Etiquetas normalizatu, hutsak eta bikoiztuak kendu."""
    normalized: list[str] = []
    for tag in tags:
        value = normalize_tag(tag)
        if value and value not in normalized:
            normalized.append(value)
    if len(normalized) > 5:
        raise ValueError("Ezin dira 5 etiketa baino gehiago gehitu")
    return normalized


class TicketBase(BaseModel):
    title: str = Field(min_length=3, max_length=120)
    description: str = Field(default="", max_length=2000)
    status: TicketStatus = TicketStatus.open
    priority: TicketPriority = TicketPriority.medium
    assignee: str | None = Field(default=None, max_length=80)
    tags: list[str] = Field(default_factory=list)

    @field_validator("title", "description", mode="before")
    @classmethod
    def strip_text(cls, value):
        if isinstance(value, str):
            return value.strip()
        return value

    @field_validator("assignee", mode="before")
    @classmethod
    def blank_assignee_to_none(cls, value):
        if isinstance(value, str):
            value = value.strip()
            return value or None
        return value

    @field_validator("tags")
    @classmethod
    def normalize_tag_list(cls, value: list[str]) -> list[str]:
        return normalize_tags(value)


class TicketCreate(TicketBase):
    pass


class TicketUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=120)
    description: str | None = Field(default=None, max_length=2000)
    status: TicketStatus | None = None
    priority: TicketPriority | None = None
    assignee: str | None = Field(default=None, max_length=80)
    tags: list[str] | None = None

    @field_validator("title", "description", mode="before")
    @classmethod
    def strip_text(cls, value):
        if isinstance(value, str):
            return value.strip()
        return value

    @field_validator("assignee", mode="before")
    @classmethod
    def blank_assignee_to_none(cls, value):
        if isinstance(value, str):
            value = value.strip()
            return value or None
        return value

    @field_validator("tags")
    @classmethod
    def normalize_tag_list(cls, value: list[str] | None) -> list[str] | None:
        if value is None:
            return None
        return normalize_tags(value)


class TicketRead(TicketBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
