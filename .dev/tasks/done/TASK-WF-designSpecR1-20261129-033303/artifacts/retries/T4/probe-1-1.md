2390bc82710c1881848cdc04b1b382fd9ae9957c
family private-leak
defect form: a page routed to the committed folder holds per-record content of a non-public repository
search: grep -n -E "cross-referenced|full_name|private" tools/acquire.py
family summary-counts
defect form: summary counts items where the AC asks for files per kind
search: grep -n -E "counts|bucket" tools/acquire.py
family pr-scope
defect form: detail, files and commits fetched only for link candidates, not for every merged pull request
search: grep -n -E "candidates|expanded|details" tools/acquire.py
before:
12:pull requests are listed but not expanded, because only linked ones can enter a
38:# later task reads it (only the path list and counts are used). Recorded in index.json.
76:    """Writes raw pages through the visibility router and counts them per repository."""
80:        self.counts, self.queries = {}, {}
98:        bucket = self.counts.setdefault(repo, {})
99:        bucket[kind] = bucket.get(kind, 0) + n
175:                if e.get("event") == "cross-referenced" and "pull_request" in e.get("source", {}).get("issue", {})
176:                and e["source"]["issue"].get("repository", {}).get("full_name", repo) == repo}
177:        candidates = link_candidates(repo, sorted(claimed), merged, timeline_prs)
178:        details = {}
179:        for pr in sorted({p for prs in candidates.values() for p in prs}):
180:            details[pr] = self.acquire_pull_request(repo, pr)
187:                 "candidates": {str(n): prs for n, prs in sorted(candidates.items())},
190:                 "pull_requests": {str(n): d for n, d in sorted(details.items())}}
192:        bucket = self.store.counts.setdefault(repo, {})
193:        bucket["claimed_issues"] = len(claimed)
194:        bucket["claim_comments"] = sum(len(v) for v in claim_comments.values())
195:        bucket["merged_pull_requests_listed"] = len(merged)
196:        bucket["pull_requests_expanded"] = len(details)
197:        bucket["files_truncated"] = sum(1 for d in details.values() if d["files_truncated"])
231:def link_candidates(repo, claimed_numbers, merged, timeline_prs):
269:        {"repository": repo, "visibility": vis[repo], "counts": dict(sorted(store.counts.get(repo, {}).items()))}
272:                            page_text(_counts_only(summary)), root)
280:def _counts_only(summary):
281:    """The committed summary holds names and counts, never per-record values."""
283:        assert all(isinstance(v, int) for v in entry["counts"].values())
290:        print(entry["repository"], entry["visibility"], entry["counts"])
coupled sites: docstring scope paragraph, Acquirer.acquire_repository, Store.counts users in run(), test_acquire fixtures and assertions on counts/candidates, index.json fields
after:
18:  redacted, so private titles and bodies never reach a committed path.
189:    def other_is_public(self, full_name):
190:        if full_name not in self._seen:
192:            ours = bool(full_name) and full_name.startswith(visibility_owner() + "/")
193:            self._seen[full_name] = ours and self._classify(full_name) == visibility.PUBLIC
194:        return self._seen[full_name]
203:            if e.get("event") == "cross-referenced" and issue is not None:
205:                origin = repository.get("full_name") or (issue.get("repository_url") or "").split("/repos/")[-1]
271:                if e.get("event") == "cross-referenced" and "pull_request" in e.get("source", {}).get("issue", {})
272:                and e["source"]["issue"].get("repository", {}).get("full_name", repo) == repo}
273:        candidates = link_candidates(repo, sorted(claimed), merged, timeline_prs)
274:        details = {pr: self.acquire_pull_request(repo, pr) for pr in sorted(merged)}
280:                 "candidates": {str(n): prs for n, prs in sorted(candidates.items())},
283:                 "pull_requests": {str(n): d for n, d in sorted(details.items())}}
290:        derived["pull_requests_expanded"] = len(details)
291:        derived["files_truncated"] = sum(1 for d in details.values() if d["files_truncated"])
326:def link_candidates(repo, claimed_numbers, merged, timeline_prs):
