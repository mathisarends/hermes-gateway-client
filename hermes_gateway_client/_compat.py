"""Pydantic's omission sentinel, public since version 2.14."""

try:
    from pydantic import MISSING as MISSING
except ImportError:
    from pydantic.experimental.missing_sentinel import MISSING as MISSING
