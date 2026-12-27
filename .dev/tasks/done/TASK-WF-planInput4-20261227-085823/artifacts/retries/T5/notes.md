T5 notes: three reviews; a second repair was needed because the first one read the display before the log, leaving it stale before later keys.
F1.6 sev=minor: no test covers a rejected command being raised.
F-r3 sev=minor: any log write during a display read stops the step, which can miss a rescue but sends no wrong key.
