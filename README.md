# FunnelTrace

Measure ordered event conversion and identify the largest drop-off.

## Usage

Python 3.11+ · Standard library only · Runs offline

```sh
python main.py
python main.py --test
python main.py --example > input.json
python main.py input.json
```

Events are listed in chronological order per session. Unrelated events are ignored.

## Example input

```json
{
  "steps": [
    "view",
    "cart",
    "buy"
  ],
  "sessions": [
    [
      "view",
      "cart",
      "buy"
    ],
    [
      "view",
      "buy"
    ],
    [
      "view"
    ]
  ]
}
```

## Example result

```json
{
  "counts": [
    3,
    1,
    1
  ],
  "lost": [
    0,
    2,
    0
  ],
  "largest_loss_at": "cart"
}
```

## Reference check

The built-in test evaluates `output["counts"] == [3,1,1]` on the example result. Edit the input file to try your own data. Intended for small, well-formed inputs.

[Source and tests](main.py) · Developed with AI assistance.

## Offline report

[View the sample input and output](https://ahmadmuntaja975-ops.github.io/My-Portofolio/#work-FunnelTrace)

Run `python main.py --report report.html` for the built-in example or `python main.py input.json --report custom.html` for your data. Open the new file in a browser. Existing files are protected from overwrites.

**Sessions reaching each step**. Bar length represents absolute magnitude. Negative values use orange. Expand the results panel to inspect the JSON. The report contains your results, so review it before sharing.
