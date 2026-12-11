# certificate-lifetime-auditor

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Identify expired, not-yet-valid and soon-to-expire certificates from a normalized validity inventory.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | Certificate IDs, validity timestamps, as-of time and warning window |
| Output | Validity classifications and renewal timing information |
| Limits | No live TLS connection, certificate parsing, chain validation or renewal. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py inventory.json
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#Certificates #Expiration #Monitoring #Python #Tls #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


Audit certificate validity windows and renewal deadlines from an offline normalized inventory.

## Usage (Python 3.10+)

```sh
python tool.py inventory.json
python -m unittest -v
```

Example JSON input:

```json
{
  "as_of": "2026-01-01T00:00:00Z",
  "warning_days": 30,
  "certificates": [
    {
      "id": "sample-cert",
      "not_before": "2025-12-01T00:00:00Z",
      "not_after": "2026-01-15T00:00:00Z"
    }
  ]
}
```

Requires ISO 8601 timestamps with explicit timezone offsets and normalizes them to UTC. The validity interval is inclusive at both ends; expired means as_of is later than not_after. Expiring means remaining seconds are at or below the warning window, but the certificate is currently valid. IDs are arbitrary labels, not hostnames; no TLS connection, private keys, certificate parsing, chain validation, revocation or automatic renewal is performed. Use only synthetic validity inventories publicly.

## License
MIT. See LICENSE.
