# Import Cheatsheet

Keep imports close to where they are used. This is a lookup guide, not a central import module.

## FastAPI
```python
from fastapi import APIRouter, Depends, FastAPI, HTTPException, status
```
## Python typing
```python
from typing import Annotated
from collections.abc import Generator
```
## Pydantic v2
```python
from pydantic import BaseModel, ConfigDict, EmailStr, Field
from pydantic_settings import BaseSettings, SettingsConfigDict
```
## SQLAlchemy 2
```python
from sqlalchemy import ForeignKey, String, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship
```
## Database setup
```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
```
## Testing
```python
import pytest
from fastapi.testclient import TestClient
from unittest.mock import Mock, patch
```

## Public GitHub examples reviewed
These examples informed the import reference; they are not dependencies:
- https://github.com/code-yeongyu/oh-my-openagent/blob/main/packages/shared-skills/skills/programming/references/python/fastapi-stack.md
- https://github.com/ericrisco/rsc-harness/blob/main/skills/fastapi/SKILL.md
- https://github.com/gabrielmoreira/agent-skills-mirror/blob/main/mirrors/repos/vasilyu1983@AI-Agents-public/skills/universal/software-backend/assets/python/template-python-fastapi-sqlalchemy.md

Always check imports against the installed package version and feature.
