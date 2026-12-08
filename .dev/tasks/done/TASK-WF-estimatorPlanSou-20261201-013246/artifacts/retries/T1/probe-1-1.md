49d1ba2cccf85df33a5a8abed6adfc6885bf4992
family ignore-shadow-dir
defect form: a directory-only ignore rule (trailing slash) is listed in an AC as a path that must be reported by git check-ignore, but the directory does not exist yet.
command: grep -nE 'shadow|local/|raw/' .dev/estimation/.gitignore
before-output:
1:local/
2:shadow/
3:dataset/*/raw/
coupled sites: the other two directory rules (local/ and dataset/*/raw/) name directories that exist on disk (.dev/estimation/local, .dev/estimation/dataset/4af79006e845/raw); only shadow/ has no directory. No other file states the shadow rule.
after:
2:shadow/ matches .dev/estimation/shadow once the directory exists (git check-ignore -v)
