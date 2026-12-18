from dataclasses import FrozenInstanceError

import pytest

from infra_agent.domain.models import ContainerSnapshot


def test_container_snapshot_defaults():
    snapshot = ContainerSnapshot(
        container_id="abc123",
        name="test-container",
        image="nginx:latest",
        status="running",
    )

    assert snapshot.exit_code is None
    assert snapshot.restart_count == 0
    assert snapshot.oom_killed is False
    assert snapshot.health is None
    assert snapshot.error is None
    assert snapshot.logs == ()


def test_container_snapshot_is_immutable():
    snapshot = ContainerSnapshot(
        container_id="abc123",
        name="test-container",
        image="nginx:latest",
        status="running",
    )

    with pytest.raises(FrozenInstanceError):
        snapshot.status = "exited"
