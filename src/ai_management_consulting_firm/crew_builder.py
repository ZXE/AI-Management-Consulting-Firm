import os
from crewai import LLM, Agent, Crew, Process, Task

def build_crew(config, on_task_done=None):
    cfg, agent_cfg, task_cfg = config
    key = os.getenv("OPENROUTER_API_KEY", "").strip()
    if not key or key.startswith("your_"):
        raise ValueError("Missing API key: set OPENROUTER_API_KEY in .env")
    llm = LLM(api_key=key, **cfg["llm"])
    agents = {n: Agent(llm=llm, verbose=cfg["verbose"], **a) for n, a in agent_cfg.items()}
    tasks = {}
    for name, t in task_cfg.items():
        tasks[name] = Task(name=name, description=t["description"],
                           expected_output=t["expected_output"], agent=agents[t["agent"]],
                           context=[tasks[c] for c in t["context"]], callback=on_task_done)
    return Crew(name=cfg["name"], agents=list(agents.values()), tasks=list(tasks.values()),
                process=Process.sequential, verbose=cfg["verbose"],
                memory=cfg["memory"], max_rpm=cfg["max_rpm"])
