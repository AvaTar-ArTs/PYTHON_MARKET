# Media inventory manifest (CSV)

**Gap filled:** Searches like “list all mp3 in folder csv” / “audio file inventory” yield forum threads. Few **simple CLIs** sold as a polished micro-product.

## Usage (stdlib only)

```bash
python3 media_manifest.py /path/to/podcast/folder -o manifest.csv
```

Add extensions:

```bash
python3 media_manifest.py ./media -o out.csv --ext .opus --ext .aiff
```

## Why it sells

Downstream: feed the CSV into transcription batches, storage audits, or client deliverables.
