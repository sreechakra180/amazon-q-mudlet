"""Run the Lua tests from Python, for computers without Lua. Needs: pip install lupa"""
import os
import sys
from pathlib import Path

import lupa.lua51 as lua51

os.chdir(Path(__file__).resolve().parent)
failed = 0
for test in ("simple_agent_test", "test_agent_api", "test_coder_tasks", "test_amazon_q"):
    lua = lua51.LuaRuntime()
    lua.execute('package.path = "./?.lua;" .. package.path')
    lua.globals().arg = lua.table_from({0: f"tests/{test}.lua"})  # some files run only when started directly
    seen = []
    lua.globals().print = lambda *a: seen.append(" ".join(str(x) for x in a))
    try:
        lua.execute(Path("tests", test + ".lua").read_text(encoding="utf-8"))
        bad = [x for x in seen if "failed" in x.lower() or x.startswith("Error")]
        result = "FAILED: " + " / ".join(bad) if bad else "passed" if any("passed" in x.lower() for x in seen) else "FAILED: no test ran"
        failed += result != "passed"
    except Exception as error:
        result, failed = f"FAILED: {str(error).splitlines()[0]}", failed + 1
    print(f"{test:<20}{result}   {sum('passed' in x.lower() for x in seen)} messages of passed tests")
sys.exit(bool(failed))
