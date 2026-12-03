# Agent 365 smoke-test target

This target runs one Python Agent Framework agent with a fixed local response.
It does not use a model service, credentials, or Agent 365 telemetry. The
provisioning pipeline adds telemetry in a disposable copy.

Use Python 3.14 on Linux ARM64. Install the approved dependency bundle before
running `python agent.py`. The command prints `Agent smoke test ready.` once.
