"""Declarative formats for ARERA office identifiers and their official detail paths."""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from datetime import date
from importlib.resources import files
from pathlib import Path
from typing import Literal
from urllib.parse import urlsplit

from pydantic import Field, field_validator

from italian_energy.domain.base import DomainModel

_IDENTIFIER = re.compile(
    r"\{number\}[-./](?:"
    r"\{office(?:_lower)?\}[-./]\{(?:short_)?year\}|"
    r"\{(?:short_)?year\}[-.]?\{office(?:_lower)?\})"
)
_DETAIL = re.compile(r"\{number\}[-.]\{(?:short_)?year\}[-.]?\{office_lower\}")
_FIELDS = {
    "number": r"(?P<number>[0-9]+)",
    "year": r"(?P<year>[0-9]{4})",
    "short_year": r"(?P<short_year>[0-9]{2})",
    "office": r"(?P<office>[A-Z]+)",
    "office_lower": r"(?P<office>[a-z]+)",
}


class _Format(DomainModel):
    identifier: str
    detail: str

    @field_validator("identifier")
    @classmethod
    def validate_identifier(cls, value: str) -> str:
        if not _IDENTIFIER.fullmatch(value):
            raise ValueError("invalid ARERA identifier template")
        return value

    @field_validator("detail")
    @classmethod
    def validate_detail(cls, value: str) -> str:
        if not _DETAIL.fullmatch(value):
            raise ValueError("invalid ARERA detail template")
        return value

    def compile_identifier(self) -> re.Pattern[str]:
        pattern = re.escape(self.identifier)
        for name, expression in _FIELDS.items():
            pattern = pattern.replace(re.escape("{" + name + "}"), expression)
        return re.compile(pattern + r"(?=\s|$)")


class _FormatFile(DomainModel):
    schema_version: Literal[1]
    revision: str = Field(pattern=r"^[0-9]+\.[0-9]+\.[0-9]+$", max_length=32)
    formats: tuple[_Format, ...] = Field(min_length=1, max_length=32)

    @field_validator("formats")
    @classmethod
    def unique_identifiers(cls, value: tuple[_Format, ...]) -> tuple[_Format, ...]:
        if len({item.identifier for item in value}) != len(value):
            raise ValueError("duplicate ARERA identifier template")
        return value


@dataclass(frozen=True, slots=True)
class AreraActFormats:
    revision: str
    sha256: str
    rules: tuple[tuple[re.Pattern[str], str], ...]

    @classmethod
    def load(cls, path: Path | None = None) -> AreraActFormats:
        source = (
            path
            if path is not None
            else files("italian_energy").joinpath("data", "arera", "acts-formats.json")
        )
        with source.open("rb") as stream:
            body = stream.read(16385)
        if len(body) > 16384:
            raise ValueError("ARERA format file exceeds 16 KiB")
        config = _FormatFile.model_validate_json(body)
        return cls(
            revision=config.revision,
            sha256=hashlib.sha256(body).hexdigest(),
            rules=tuple((item.compile_identifier(), item.detail) for item in config.formats),
        )

    def parse(self, text: str, published: date, url: str) -> str | None:
        """Return None only for layouts outside the configured office formats."""
        matches = [
            (match, detail)
            for pattern, detail in self.rules
            if (match := pattern.match(text)) is not None
        ]
        if not matches:
            return None
        if len(matches) != 1:
            raise ValueError("ambiguous ARERA identifier")
        match, detail = matches[0]
        year = f"{published.year:04d}"
        fields = match.groupdict()
        if fields.get("year", year) != year or fields.get("short_year", year[-2:]) != year[-2:]:
            raise ValueError("ARERA identifier year does not match the date")
        expected = detail.format(
            number=match["number"],
            year=year,
            short_year=year[-2:],
            office_lower=match["office"].lower(),
        )
        link = urlsplit(url)
        if (
            link.scheme != "https"
            or link.netloc.lower() not in {"arera.it", "www.arera.it"}
            or link.path != f"/atti-e-provvedimenti/dettaglio/{expected}"
            or link.query
            or link.fragment
        ):
            raise ValueError("ARERA detail link does not match the identifier")
        return match.group(0)
