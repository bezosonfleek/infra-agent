import docker

from infra_agent.domain.models import ContainerSnapshot

def collect_containers() -> list[ContainerSnapshot]:
    client = docker.from_env()

    containers = client.containers.list(all=True)

    snapshots = []

    for container in containers:
        attrs  = container.attrs
        state  = attrs["State"]
        config = attrs["Config"]

        try:
            logs = tuple(
                container.logs(tail=50)
                .decode("utf-8", errors="replace")
                .splitlines()
            )
        except docker.errors.APIError:
            logs = ()

        snapshot = ContainerSnapshot(
            container_id=container.short_id,
            name=container.name,
            image=container.image.tags[0] if container.image.tags else container.image.short_id,
            status=container.status,
            exit_code=state["ExitCode"],
            restart_count=attrs["RestartCount"],
            oom_killed=state["OOMKilled"],
            health=state.get("Health", {}).get("Status"),
            error=state["Error"] or None,
            logs=logs,
        )

        snapshots.append(snapshot)

    return snapshots