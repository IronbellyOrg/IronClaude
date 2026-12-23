51fd6cf24c6a22143a5ddb7e5ed9c6eda4bbffb6
family case-file-list: a list of required files is read from disk instead of from the manifest.
search: grep -n case_pairs .dev/issues/1104/research/run.py
before: 755:def case_pairs(ctx: Ctx, set_name: str) -> list[Path]:
before: 765:        for folder in case_pairs(ctx, set_name):
before: 882:    for folder in case_pairs(ctx, args.set):
coupled: frozen_files, cmd_measure, later the scorer.
after: 755:def set_pairs(conf: dict, set_name: str) -> list[list[int]]:
after: 765:    return [folder / pair_id(*p) for p in set_pairs(manifest(ctx), set_name)]
