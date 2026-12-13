---
description: Keeping secret values out of reach (floor)
---

## Secrets (floor)

Don't read secret values into context, and keep them out of output, logs, command arguments and git. Refer to a credential by its entry in the credential store, never by its value. If retrieval fails, stop rather than fall back or ask for the value.
