"""Old plain-text summary writer, superseded by the totals dict from Pipeline.run."""


def write_summary(path, totals):
    with open(path, "w") as fh:
        for key, value in totals.items():
            fh.write(f"{key}: {value}\n")
