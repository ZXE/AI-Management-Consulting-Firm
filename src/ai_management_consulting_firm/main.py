from dotenv import load_dotenv
from .config_loader import ROOT, load_config
from .crew_builder import build_crew
from .report_generator import save_reports
from .utils import get_logger, validate

def run(inputs, on_task_done=None):
    load_dotenv(ROOT / ".env", override=True)
    errors = validate(inputs)
    if errors:
        raise ValueError("; ".join(errors))
    log = get_logger()
    outputs = {}

    def done(result):
        outputs[result.name] = result.raw
        log.info("Task finished: %s", result.name)
        if on_task_done:
            on_task_done(result.name)

    try:
        build_crew(load_config(), done).kickoff(inputs=inputs)
    except Exception:
        if outputs:  # keep finished work if a later task fails
            save_reports(inputs["client_name"] + " (partial)", outputs, ROOT)
        raise
    return outputs, save_reports(inputs["client_name"], outputs, ROOT)
