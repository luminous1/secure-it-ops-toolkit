from datetime import datetime, timezone

def incident_report(title,severity="medium",summary=""):
    return f"# Incident: {title}\n\n- Severity: {severity}\n- Created: {datetime.now(timezone.utc).isoformat()}\n\n## Summary\n{summary or 'To be completed.'}\n\n## Impact\n\n## Timeline\n\n## Root cause\n\n## Actions taken\n\n## Prevention\n"
