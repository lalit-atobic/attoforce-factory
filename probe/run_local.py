"""Local model probe: run one task against a model and count tool calls."""
import asyncio, os, sys, time
os.environ.setdefault("AWS_REGION", "ap-south-1")
from strandly.core.config import Config
from strandly.core.context import RuntimeContext
from strandly.core.agent import build_agent

import strandly.core.agent as _a
from strands.sandbox.not_a_sandbox_local_environment import NotASandboxLocalEnvironment
_a.build_sandbox = lambda config, ctx=None: NotASandboxLocalEnvironment()
model, effort = sys.argv[1], sys.argv[2]
cwd = os.path.expanduser(os.environ.get("PROBE_CWD", "~/attoforce-factory/playground"))
TASK = os.environ.get("PROBE_TASK", "Run the tests, read src/itsdangerous/timed.py, and summarize how expiry is checked.")

async def main():
    cfg = Config.load({"AWS_PROFILE": "rohit-sandbox", "AWS_REGION": "ap-south-1",
                       "STRANDLY_MODEL": model, "STRANDLY_EFFORT": effort,
                       **{k: v for k, v in os.environ.items() if k.startswith("STRANDLY_")}})
    ctx = RuntimeContext(cwd=cwd, session_id=f"probe-{int(time.time())}", model=model, effort=effort)
    agent = await build_agent(cfg, ctx)
    t = time.time()
    res = await agent.invoke_async(TASK)
    calls = res.metrics.tool_metrics
    print("MODEL", model, "secs", round(time.time() - t), "tools", {k: v.call_count for k, v in calls.items()})
    print(str(res)[:800])

asyncio.run(main())
