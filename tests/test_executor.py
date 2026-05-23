import asyncio

from src.agent.executor import AgentExecutor


async def _handler(agent_id, task):
    return {"ok": True, "agent_id": agent_id, "task_id": task.get("id")}


async def _error_handler(agent_id, task):
    raise RuntimeError("boom")


class TestAgentExecutor:
    def test_keeps_only_latest_results_with_max_results_bound(self):
        executor = AgentExecutor(max_results=2)

        id1 = asyncio.run(executor.execute("a1", {"id": "t1"}, _handler))
        id2 = asyncio.run(executor.execute("a1", {"id": "t2"}, _handler))
        id3 = asyncio.run(executor.execute("a1", {"id": "t3"}, _handler))

        assert executor.get_result(id1) is None
        assert executor.get_result(id2) is not None
        assert executor.get_result(id3) is not None

    def test_stores_error_payload_and_applies_result_bound(self):
        executor = AgentExecutor(max_results=1)

        ok_id = asyncio.run(executor.execute("a1", {"id": "ok"}, _handler))
        err_id = asyncio.run(executor.execute("a1", {"id": "err"}, _error_handler))

        assert executor.get_result(ok_id) is None
        err = executor.get_result(err_id)
        assert err is not None
        assert err["error"] == "boom"
