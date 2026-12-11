# certificate-lifetime-auditor

Created and owned by Shoukhin.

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
