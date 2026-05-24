"""CLI entry point for the agent orchestrator."""

import argparse
import sys
from typing import Callable

from src.common.logging import configure_logging


def _deploy_agent(manifest: str) -> None:
    """Deploy an agent from the provided manifest path.

    Placeholder runtime hook. Raises are handled by ``handle_deploy``.
    """
    print(f"Deploying agent from manifest: {manifest}")


def handle_init(args: argparse.Namespace) -> int:
    print(f"Initializing project: {args.name}")
    return 0


def handle_deploy(args: argparse.Namespace, deployer: Callable[[str], None] = _deploy_agent) -> int:
    try:
        deployer(args.manifest)
        return 0
    except Exception as exc:
        print(f"Deploy failed: {exc}", file=sys.stderr)
        return 1


def handle_status(args: argparse.Namespace) -> int:
    print("Checking agent status...")
    return 0


def handle_logs(args: argparse.Namespace) -> int:
    print(f"Fetching logs for agent: {args.agent_id}")
    return 0


def cli(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Agent Orchestrator CLI")
    parser.add_argument("--config", "-c", help="Path to config file")
    parser.add_argument("--verbose", "-v", action="store_true", help="Enable verbose output")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    init_parser = subparsers.add_parser("init", help="Initialize a new project")
    init_parser.add_argument("name", help="Project name")

    deploy_parser = subparsers.add_parser("deploy", help="Deploy an agent")
    deploy_parser.add_argument("manifest", help="Path to agent manifest file")

    status_parser = subparsers.add_parser("status", help="Show agent status")
    status_parser.add_argument("--watch", "-w", action="store_true", help="Watch mode")

    logs_parser = subparsers.add_parser("logs", help="View agent logs")
    logs_parser.add_argument("agent_id", help="Agent ID")
    logs_parser.add_argument("--tail", "-t", type=int, default=50, help="Number of lines")

    args = parser.parse_args(argv)

    if args.verbose:
        configure_logging("DEBUG")
    else:
        configure_logging("INFO")

    if args.command == "init":
        return handle_init(args)
    if args.command == "deploy":
        return handle_deploy(args)
    if args.command == "status":
        return handle_status(args)
    if args.command == "logs":
        return handle_logs(args)

    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(cli())
