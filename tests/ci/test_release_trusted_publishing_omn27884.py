# SPDX-FileCopyrightText: 2025 OmniNode.ai Inc.
# SPDX-License-Identifier: MIT
"""OMN-27884: the release workflow publishes with PyPI trusted publishing."""

from pathlib import Path

import pytest

RELEASE = Path(__file__).resolve().parents[2] / ".github" / "workflows" / "release.yml"


@pytest.fixture(scope="module")
def release_text() -> str:
    return RELEASE.read_text(encoding="utf-8")


@pytest.mark.unit
def test_release_job_grants_id_token_write(release_text: str) -> None:
    assert "id-token: write" in release_text


@pytest.mark.unit
def test_publish_uses_trusted_publishing_always(release_text: str) -> None:
    assert "uv publish --trusted-publishing always" in release_text


@pytest.mark.unit
def test_release_reads_no_pypi_token(release_text: str) -> None:
    assert "PYPI_TOKEN" not in release_text
    assert "UV_PUBLISH_TOKEN" not in release_text
