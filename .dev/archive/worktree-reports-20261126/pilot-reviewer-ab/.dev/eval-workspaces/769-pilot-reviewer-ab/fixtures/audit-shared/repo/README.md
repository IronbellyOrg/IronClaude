# tally

Small library that totals rows into weekly summaries.

## Usage

    from tally import Pipeline

    p = Pipeline("weekly")
    p.add({"id": 1})
    totals = p.run()

`Pipeline` calls the optional `on_done` callback with the totals after every run.

## Development

    pip install -e .
    python -m pytest

## Deploy

`make deploy` runs `scripts/deploy.sh`, which syncs `build/site` to the web host.
