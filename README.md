# CI Matrix Coverage Auditor

Created and owned by Shoukhin.

Compare required build and test matrix combinations against recorded outcomes to identify missing, failed, incomplete and duplicate executions.

## Usage

Python 3.10+; standard library only. Save the following example as input.json:

```json
{
  "required": [
    {
      "os": "linux",
      "python": "3.10"
    },
    {
      "os": "windows",
      "python": "3.10"
    }
  ],
  "observations": [
    {
      "axes": {
        "os": "linux",
        "python": "3.10"
      },
      "status": "success"
    },
    {
      "axes": {
        "os": "windows",
        "python": "3.10"
      },
      "status": "running"
    }
  ]
}
```

```sh
python tool.py input.json
python -m unittest -v
```

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | CLI |
| Runtime | Python 3.10+ |
| Input | Explicit required matrix entries and observed runs for a single reviewed revision; each entry is a string-valued axis mapping. |
| Output | Per-combination coverage status, missing and unexpected combinations, duplicate observations and overall gate result. |
| Limitations | Offline strict coverage audit, not a CI provider API integration. Does not infer matrix exclusions, retries, revision identity or actual test correctness. Duplicate observations require explicit reconciliation before a pass. |

The source and documented examples are authoritative; no external execution permission is implied. Use synthetic or authorized inputs. Exit 0 indicates complete successful coverage, 1 findings, and 2 invalid input.

Machine-readable discovery: [project-metadata.json](project-metadata.json), [llms.txt](llms.txt).

## Search topics

#Ci #ContinuousIntegration #TestCoverage #ReleaseEngineering #QualityGates #Python #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

## License
MIT. See LICENSE.
