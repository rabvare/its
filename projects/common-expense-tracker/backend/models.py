"""Pydantic models — the shapes of data going in and out of the API."""
from pydantic import BaseModel, Field


class TransactionIn(BaseModel):
    """What a client sends when creating a transaction."""
    date: str = Field(..., examples=["2026-05-01"])
    category: str = Field(..., examples=["Groceries"])
    merchant: str = Field(..., examples=["Migros"])
    amount: float = Field(..., examples=[-42.50])
    type: str = Field(..., examples=["expense"])  # "expense" or "income"


class Transaction(TransactionIn):
    """A stored transaction (same as TransactionIn plus its id)."""
    id: int
