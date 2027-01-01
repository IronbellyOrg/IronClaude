# Offline Use for the HallGuide Audio App: Implementation Task Plan
Status: ready for implementation
Scope: mobile app, content service, pack builder
Target release: app version 5.0
## 1. Context
HallGuide is the audio guide of the Tessen Hall Museum. A visitor types the number shown next to
an exhibit (a "stop") and the app streams the recording. Today nothing is stored on the phone, so
a stop fails wherever the signal is missing. A survey found no usable signal at 31 of 240 stops.
This plan adds downloadable content packs, playback from those packs, and later delivery of the
listening events that were recorded without a network.
### 1.1 Current numbers
| Item                                    | Value                         |
|-----------------------------------------|-------------------------------|
| Floors                                  | 3 (F1, F2, F3)                |
| Stops per floor                         | 80                            |
| Stop numbers                            | F1 1-80, F2 81-160, F3 161-240 |
| Languages                               | 6                             |
| Average recording                       | 90 s at 64 kbit/s = 0.72 MB   |
| Average image                           | 0.15 MB                       |
| Average transcript                      | 0.005 MB                      |
| Visitors on a busy day                  | 1,200                         |
| Visitor wireless, per phone             | 20 Mbit/s                     |
### 1.2 Pack sizing
One pack holds one floor in one language: 80 x (0.72 + 0.15 + 0.005) MB = 70 MB. Compression
gains less than 1 % because the media is already compressed, so 70 MB is used for both the archive
and the unpacked files. One language is 3 packs or 210 MB. The full set is 6 x 3 = 18 packs.
At 20 Mbit/s one pack downloads in about 28 s.
### 1.3 Repository layout
- `packer/` builds packs from published content.
- `service/` is the content service that the app talks to.
- `app/` is the mobile app, with an embedded SQL database at schema version 11.
## 2. Constraints
- **C1 Offline playback.** Every stop of an installed pack plays with no network at all, including
  when the app is started without a network.
- **C2 Storage.** Installed packs use at most 500 MB per phone. Files in staging do not count.
- **C3 Mobile data.** Packs download over the visitor wireless network by default. Over mobile data
  they download only after the visitor has confirmed the size.
- **C4 Corrections.** A correction published by the editors reaches every phone that has the app
  open on the visitor wireless network within 24 hours of publication.
- **C5 Events.** No listening event is lost. Events recorded offline are delivered once a network
  is available, and the service stores each event once.
- **C6 Outdated content.** After 30 days without a successful manifest check the app shows an
  "outdated content" notice. The pack stays playable.
- **C7 Streaming.** Visitors who install no pack see no change in behaviour.
- **C8 Feature flag.** Downloads, the Downloads screen and local playback are behind the flag
  `offline_packs`. The app fetches flag values from the service at every start and holds them in
  memory only; if the fetch fails, every flag counts as off.
- **C9 Units.** 1 MB is 1,000,000 bytes. Stored times are UTC. Durations in data are milliseconds.
- **C10 Privacy.** Events carry a random visit number and no personal data.
Out of scope: floor maps, video, and packs that mix languages.
## 3. Tasks
Tasks are done in the order given. Each task is merged only when its acceptance criteria pass.
### Task 1: Build content packs and the manifest
Files:
- `packer/src/build.ts` (new)
- `packer/src/manifest.ts` (new)
- `packer/schedule.yaml` (change)
- `packer/test/build.test.ts` (new)
Steps:
1. For each of the 18 language and floor pairs, collect the published recordings, images and
   transcripts.
2. Write `index.json` with one entry per stop: `stopNumber`, `title`, `audioFile`, `imageFile`,
   `transcriptFile`, `durationMs`.
3. Put `index.json` and the media into a tar archive, with sorted entries and fixed timestamps so
   that equal content gives equal bytes.
4. Compute the SHA-256 of the tar archive, then compress it to `<packId>-<version>.pack`.
   `packId` is language and floor, for example `fr-F2`.
5. Compare the SHA-256 with the one in the previous manifest. If it is equal, reuse the previous
   version and file. If not, raise the version by 1.
6. Write one manifest entry per pack: `packId`, `language`, `floor`, `version`, `fileName`,
   `sizeBytes` (size of the `.pack` file), `sha256` (the value from step 4), `stopCount`.
7. Upload new packs first and the manifest last, so the manifest never names a missing file.
8. Keep the current version and the two before it for each pack. Delete older files.
9. Schedule the build every night at 02:00 UTC. There is no other trigger.
Acceptance criteria:
- A build of the test content produces 18 packs and a manifest with 18 entries.
- A second build without content changes leaves all 18 versions unchanged and uploads no pack.
- If one recording is missing, the build exits with an error and the old manifest stays in place.
- No `.pack` file is larger than 75 MB.
### Task 2: Serve packs, manifest and flag
Files:
- `service/src/routes/packs.ts` (new)
- `service/src/routes/flags.ts` (change)
- `service/test/packs.test.ts` (new)

Steps:
1. Add `GET /v1/packs/manifest`. Return the manifest with an `ETag` header, and answer 304 when
   `If-None-Match` matches.
2. Add `GET /v1/packs/files/{fileName}` with support for byte ranges (status 206). Return 404 for
   a file that has been deleted.
3. Add the flag `offline_packs` with a percentage from 0 to 100, initially 0.
4. Map each random install number to a bucket from 0 to 99. The flag is on when the bucket is
   lower than the percentage.

Acceptance criteria:
- A range request for bytes 0-3999999 returns status 206 and exactly 4,000,000 bytes.
- An unchanged manifest returns 304 with an empty body.
- At 0 % the flag is on for no bucket, at 5 % for buckets 0-4, and at 100 % for all buckets.

### Task 3: Extend the database on the phone
Files:
- `app/src/db/migrations/012_offline.sql` (new)
- `app/src/db/schema.ts` (change)
- `app/test/db/migration012.test.ts` (new)

Steps:
1. Create `pack`: `pack_id` (unique), `language`, `floor`, `version`, `size_bytes`,
   `installed_at`, `last_used_at`.
2. Create `pack_stop`, one row per stop of an installed pack: `pack_id`, `stop_number`, `title`,
   `audio_path`, `image_path`, `transcript_path`, `duration_ms`. The pair `pack_id` and
   `stop_number` is unique. Rows are removed automatically together with their `pack` row.
3. Create `download`: `pack_id` (unique), `version`, `bytes_received`, `state` (`queued`,
   `running` or `failed`).
4. Create `event_queue`: `event_id` (unique), `created_at`, `type`, `stop_number`, `position_ms`,
   `visit_number`, `detail`. `stop_number` and `position_ms` may be empty.
5. Create `sync_state` with one row holding `last_manifest_check_at` and `manifest_etag`.
6. Leave the existing table `playback_position` untouched.

Acceptance criteria:
- A version 11 database with 50 rows in `playback_position` still has the same 50 rows afterwards.
- A fresh install and an upgraded install end with the same schema.
- Deleting a `pack` row removes its `pack_stop` rows.

### Task 4: Download packs
Files:
- `app/src/offline/downloader.ts` (new)
- `app/src/offline/network.ts` (new)
- `app/test/offline/downloader.test.ts` (new)

Steps:
1. At app start, and every hour while the app is open, look at `last_manifest_check_at`. Fetch the
   manifest only if it is empty or at least 24 hours old. Otherwise use the stored copy.
2. After a 200 or 304 answer, update `sync_state`. After a 200 answer, also save the manifest body
   as `offline/manifest.json`.
3. If the manifest has a higher version of an installed pack, queue its download without asking,
   but only on the visitor wireless network.
4. Before a download, apply C3 and require free space of at least 2 x `sizeBytes`, which covers
   the archive and the unpacked files together.
5. Download one pack at a time in ranges of 4 MB. Save `bytes_received` after each range and
   resume from there after an interruption.
6. Publish `rateBps`, the download rate in bits per second averaged over the last 5 s.
7. When the last range has arrived, compute the SHA-256 of the `.pack` file as received and
   compare it with `sha256` from the manifest. On a mismatch delete the file and download it once
   more. After a second mismatch set the state to `failed`.
8. On a 404, or if the manifest now has a higher version than the partial file, delete the partial
   file, fetch the manifest regardless of its age, and start again.

Acceptance criteria:
- A download cut after 40 MB resumes at 40 MB and does not request earlier ranges again.
- A file with one altered byte is never passed to the installer.
- For a pack of 70 MB, 139 MB of free space is refused and 140 MB is accepted.
- On mobile data no pack request is sent before the visitor confirms.

### Task 5: Install packs and limit storage
Files:
- `app/src/offline/installer.ts` (new)
- `app/src/offline/eviction.ts` (new)
- `app/test/offline/installer.test.ts` (new)

Steps:
1. Unpack the archive into `offline/staging/<packId>`.
2. Read `index.json`. Check that it has `stopCount` entries and that every listed file exists. If
   not, delete the staging directory and set the download state to `failed`.
3. Add the size of the new pack to the installed total, leaving out an older version of the same
   pack. While the result is above 500 MB, evict the pack with the oldest `last_used_at`: delete
   its `pack` row, then its directory. Never evict the pack that is playing.
4. Rename the staging directory to `offline/packs/<packId>-<version>`.
5. In one transaction, insert or update the `pack` row with the new version, size and install
   time, set `last_used_at` to the install time, and delete the `download` row.
6. Delete the archive. Delete the directory of the older version once no recording from it plays.
7. At app start, delete staging directories and pack directories that have no matching `pack` row.

Acceptance criteria:
- Stopping the app during step 1, 4 or 5 leaves the older version of the pack installed.
- An `index.json` with 79 of 80 stops is refused.
- Eviction is tested by installing all three floors in two languages on an empty phone; the
  installed total is at most 500 MB at the end.

### Task 6: Play from installed packs
Files:
- `app/src/player/source.ts` (change)
- `app/src/player/player.ts` (change)
- `app/test/player/source.test.ts` (change)

Steps:
1. In `resolveSource(stopNumber, language)`, return the streaming address if `offline_packs` is
   off.
2. If it is on, look up the stop in `pack_stop` joined with `pack` for the chosen language. If a
   row exists, return its local paths and set `last_used_at` of the pack to the current time.
3. If no row exists, return the streaming address. If there is also no network, show the message
   "This stop is not on your phone yet".
4. Show title, image and transcript from the same source as the recording.
5. Read and write `playback_position` in the same way for both sources.

Acceptance criteria:
- Tests cover all four combinations of flag on or off and stop found or not found.
- A local recording starts within 300 ms of the tap on the reference phone.
- With the flag off, the requests sent are identical to those of the previous release.
- A recording paused at 45 s while streaming resumes at 45 s from the pack.

### Task 7: Queue and deliver listening events
Files:
- `app/src/events/queue.ts` (new)
- `app/src/events/sync.ts` (new)
- `service/src/routes/events.ts` (change)
- `service/test/events.test.ts` (change)

Steps:
1. Write every event to `event_queue` with a random `event_id`, online and offline alike. The
   queue is used whatever the value of the flag.
2. While a network is available, run the sync every 60 s and once when the network returns. Each
   run sends batches until the queue is empty.
3. For each batch, read the oldest 100 rows and delete them from `event_queue` in one transaction,
   then send them to `POST /v1/events/batch` with a timeout of 10 s.
4. After a timeout or a 5xx answer, end the run and wait 30 s before the next one. Double the wait
   after each further failure, up to 15 minutes. Reset it after a success.
5. In the service, store the events of a batch in one transaction and skip each `event_id` that is
   already stored. Answer 200 with the number of new events.
6. In the service, answer 413 to a batch of more than 100 events.

Acceptance criteria:
- 250 events recorded offline arrive in three batches of 100, 100 and 50.
- Sending the same batch twice stores each event once.
- A batch of 100 is accepted and a batch of 101 gets status 413.

### Task 8: Add the Downloads screen and notices
Files:
- `app/src/screens/DownloadsScreen.tsx` (new)
- `app/src/strings/` (change, one file per language)
- `app/test/screens/downloads.test.tsx` (new)

Steps:
1. For the chosen language, list the three floors with size in MB and state: not installed,
   downloading, installed or failed. A failed pack has a "Try again" button.
2. On mobile data, ask for confirmation first, for example "Download 70 MB using mobile data?".
3. During a download show a progress bar and the time left in seconds, computed as the bytes still
   to be received divided by `rateBps`.
4. Offer "Remove" for each installed pack. It deletes the pack in the same way as eviction and is
   disabled while the pack is playing.
5. Show the "outdated content" notice when `last_manifest_check_at` is more than 14 days ago.
6. Add all new texts in the 6 languages, and labels for screen readers.

Acceptance criteria:
- The screen is not reachable when `offline_packs` is off.
- Removing a pack frees its space and its state becomes "not installed".
- The notice does not block playback.
- No text is missing in any of the 6 languages.

### Task 9: Measure and test the whole flow
Files:
- `app/src/offline/metrics.ts` (new)
- `service/src/metrics/offline.ts` (new)
- `app/test/e2e/offline.test.ts` (new)
- `docs/offline-runbook.md` (new)

Steps:
1. Send `download_started`, `download_succeeded`, `download_failed` and `offline_play_started`
   through the event queue. Put the pack and, for failures, the reason in `detail`.
2. In the service, chart download success as succeeded / (succeeded + failed), per hour and per
   day, next to the existing chart of crash-free sessions.
3. Automate one end-to-end run: download `en-F1`, install it, play stop 12, deliver the events.
4. Do a walk test with 10 phones over all 31 stops without signal.
5. Describe the charts, the flag and the rollback of section 4.3 in the runbook.

Acceptance criteria:
- The end-to-end run passes on the oldest and the newest supported system version.
- In the walk test all 31 stops play on all 10 phones.
- A forced download failure appears in the hourly chart with its reason.

## 4. Rollout
### 4.1 Order
1. Deploy the service changes of Tasks 2, 7 and 9 with `offline_packs` at 0 %.
2. Switch on the nightly pack build. Continue after three good nights in a row, each with 18
   manifest entries.
3. Release app version 5.0 with the flag still at 0 %. Check for 2 days that crash-free sessions
   are at least 99.5 %.
4. Raise the flag through the stages below.

### 4.2 Stages
| Stage | Flag  | Minimum duration | Minimum finished downloads |
|-------|-------|------------------|----------------------------|
| A     | 5 %   | 3 days           | 100                        |
| B     | 25 %  | 4 days           | 500                        |
| C     | 100 % | stays on         | not applicable             |

Move to the next stage when the minimum duration and the minimum number of downloads are reached,
download success over the stage is at least 97 %, and crash-free sessions are at least 99.5 %. If
the numbers are lower but no rollback trigger applies, stay in the stage and investigate.

### 4.3 Rollback
- Triggers: download success below 90 % in one hour with at least 20 finished downloads, or
  crash-free sessions below 99 % over one day.
- Action: the release lead sets `offline_packs` to 0 %. Phones follow at their next app start.
- Installed packs stay on the phone unused and are used again when the flag is raised.
- Waiting events are still delivered, because the queue does not depend on the flag.
- The database stays at schema version 12. No downgrade is needed.

### 4.4 Completion
The work is complete after 14 days in stage C without a rollback trigger. The flag then stays in
place at 100 % as an off switch.
