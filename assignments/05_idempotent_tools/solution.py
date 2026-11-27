import json

class ToolExecutor:
    def __init__(self):
        self._results = {}

    def execute(self, tenant: str, key: str, payload: dict, tool):
        fingerprint = json.dumps(payload, sort_keys=True, separators=(",", ":"), allow_nan=False)
        scoped = (tenant, key)
        if scoped in self._results:
            old, result = self._results[scoped]
            if old != fingerprint:
                raise ValueError("idempotency conflict")
            return result
        result = tool(payload)
        self._results[scoped] = (fingerprint, result)
        return result
