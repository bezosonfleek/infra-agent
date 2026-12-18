from dataclasses import dataclass


@dataclass(frozen=True)
class ContainerSnapshot:
    container_id: str
    name: str
    image: str
    status: str
    exit_code: int | None = None
    restart_count: int = 0
    oom_killed: bool = False
    health: str | None = None
    error: str | None = None
    logs: tuple[str, ...] = ()
