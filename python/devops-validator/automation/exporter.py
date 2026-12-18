import json
import logging
from datetime import datetime, timezone
from pathlib import Path

from .models import CommandResult, SummaryResult

logger = logging.getLogger(__name__)

def export_report(
    results: dict[str, CommandResult],
    summary: SummaryResult,
    filename: str,
) -> None:


    report = {
        "application": "DevOps Environment Validator",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "summary": summary,
        "results": results,
    }
    logger.debug("Starting the  Export: %s", filename)

    path = Path(filename)

    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(report, indent=2), encoding="utf-8")

        logger.info("Report successfully exported to: %s", path)
    except OSError as e:
        logger.error("Failed to write report: %s", e)
        raise

