from __future__ import annotations

from typing import Any, Dict, Iterable

from pydantic import BaseModel, ConfigDict, Field


class Position(BaseModel):
    model_config = ConfigDict(validate_assignment=True)

    long: float = Field(default=0.0, ge=0.0)
    short: float = Field(default=0.0, ge=0.0)
    long_cost_basis: float = Field(default=0.0, ge=0.0)
    short_cost_basis: float = Field(default=0.0, ge=0.0)
    short_margin_used: float = Field(default=0.0, ge=0.0)


class RealizedGains(BaseModel):
    model_config = ConfigDict(validate_assignment=True)

    long: float = 0.0
    short: float = 0.0


class Portfolio(BaseModel):
    model_config = ConfigDict(validate_assignment=True)

    cash: float = Field(default=0.0, ge=0.0)
    margin_requirement: float = Field(default=0.0, ge=0.0)
    margin_used: float = Field(default=0.0, ge=0.0)
    positions: Dict[str, Position] = Field(default_factory=dict)
    realized_gains: Dict[str, RealizedGains] = Field(default_factory=dict)

    @classmethod
    def create_empty(
        cls,
        tickers: Iterable[str],
        initial_capital: float,
        initial_margin_requirement: float = 0.0,
    ) -> "Portfolio":
        return cls(
            cash=initial_capital,
            margin_requirement=initial_margin_requirement,
            margin_used=0.0,
            positions={ticker: Position() for ticker in tickers},
            realized_gains={ticker: RealizedGains() for ticker in tickers},
        )

    @classmethod
    def from_data(cls, data: Any) -> "Portfolio":
        if isinstance(data, cls):
            return data
        return cls.model_validate(data)

    def to_dict(self) -> Dict[str, Any]:
        return self.model_dump(mode="python")
