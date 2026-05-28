"""OpenDevin Prototype — starter scaffold."""

from datetime import datetime


def run_agent(task: str) -> str:
    return f"[OpenDevin Prototype] task accepted: {task}"


if __name__ == '__main__':
    now = datetime.utcnow().isoformat()
    print(f"OpenDevin Prototype started at {now}Z")
    print(run_agent('demo'))
