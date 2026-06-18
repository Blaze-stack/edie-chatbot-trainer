# Edie Chatbot Trainer

Status: active rebuild.

This trainer now works offline from local files instead of connecting to Discord as a selfbot. Feed it `.txt`, `.csv`, or `.json` exports that you have permission to use, and it will produce a cleaned `patterns.json` file for Edie-style experiments.

## Quick Start

```bash
python trainer.py messages.txt -o patterns.json
python trainer.py export.csv old-patterns.json -o patterns.json
```

CSV files can use a `message` column. JSON files can be either a list of strings or an object with a `speechPatterns` list.

## Privacy

The trainer redacts common email addresses, US-style phone numbers, and Discord invite links. Review outputs before publishing datasets.

## Testing

```bash
python -m unittest discover -s tests
```
