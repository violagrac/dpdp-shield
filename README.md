# DPDP Shield

Mask potential Indian identifiers in English, Hindi and Hinglish text before sending it to a model.

## Run locally

Python 3.9 or later. No API keys or external services required.

```sh
python3 main.py
python3 -m unittest -v
```

## Pipeline

Run `python3 main.py --stdin < sample.txt` to process local text. The first output is the masked text and the last line holds counts. Import `redact(text)` for application use. The function normalizes decimal digits, removes invisible format characters and resolves overlaps in one pass. Email matches take priority over UPI handles.

## Limits

This detects shapes, not identity or validity. Account-like strings can trigger false positives. Spelled-out numbers and unusual formats can escape detection. Normalization can change typography. Review the output before sharing. This is a local prototype, with no claim of legal compliance.

## Reproduce the demo

The output below comes from the bundled synthetic examples.

```text
Mera PAN [PAN_1] hai. फोन [PHONE_1], UPI [UPI_1] aur ID [AADHAAR_1].
{"AADHAAR": 1, "PAN": 1, "PHONE": 1, "UPI": 1}
```
