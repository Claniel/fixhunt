# fixhunt report

Generated 2026-12-25 by fixhunt 0.2.0 for the newcomers preset. 122 issues worth a look in 13 projects.

Scores and AI policy labels are a starting point. Open the issue and the contribution guide before you start.

Difficulty with a ? is an estimate from the issue text. Without it, the project set the level with a label, keyword or tag.

| Project | AI policy | Merged from outside (90 days) | Easy | Normal | Hard |
|---|---|---|---|---|---|
| [KAFKA (issues.apache.org/jira)](#kafka-issuesapacheorgjira) | AI allowed with rules |  | 0 | 11 | 1 |
| [Apache newcomer bugs (issues.apache.org/jira)](#apache-newcomer-bugs-issuesapacheorgjira) | AI allowed with rules |  | 11 | 0 | 0 |
| [Firefox (bugzilla.mozilla.org)](#firefox-bugzillamozillaorg) | AI allowed with rules |  | 2 | 0 | 0 |
| [horizon (launchpad.net)](#horizon-launchpadnet) | AI disclosure required |  | 0 | 5 | 1 |
| [neutron (launchpad.net)](#neutron-launchpadnet) | AI disclosure required |  | 6 | 0 | 0 |
| [Core (bugzilla.mozilla.org)](#core-bugzillamozillaorg) | AI allowed with rules |  | 20 | 0 | 0 |
| [inkscape/inbox (gitlab.com)](#inkscapeinbox-gitlabcom) | No AI policy found | 0 (all) | 1 | 28 | 0 |
| [GNOME/gnome-text-editor (gitlab.gnome.org)](#gnomegnome-text-editor-gitlabgnomeorg) | No AI policy found | 7 (all) | 4 | 11 | 1 |
| [GNOME/gnome-calendar (gitlab.gnome.org)](#gnomegnome-calendar-gitlabgnomeorg) | Forbids AI | 48 (all) | 7 | 0 | 0 |
| [Codeberg/pages-server (codeberg.org)](#codebergpages-server-codebergorg) | No AI policy found | 0 (all) | 1 | 12 | 0 |
| [forgejo/forgejo](https://codeberg.org) | could not scan | | | | |
| [KDE junior jobs](https://bugs.kde.org) | could not scan | | | | |
| [okular](https://bugs.kde.org) | could not scan | | | | |

## KAFKA (issues.apache.org/jira)

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> Given the above, code generated in whole or in part using AI can be contributed if the contributor ensures that:  
> from [Apache Software Foundation policy (curated)](https://www.apache.org/legal/generative-tooling.html)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 71 | normal? (clear steps to reproduce) | [KAFKA-21889 Idle connection expiry is counted as a failed metadata update and can block send() for seconds](https://issues.apache.org/jira/browse/KAFKA-21889) | filed as a Bug, has steps to reproduce, has an error log or stack trace, active in the last 2 weeks |
| 63 | normal? (clear steps to reproduce) | [KAFKA-21840 KafkaOffsetBackingStore future may block indefinitely when remaining timeout reaches zero](https://issues.apache.org/jira/browse/KAFKA-21840) | filed as a Bug, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 63 | normal? (clear steps to reproduce) | [KAFKA-21826 TransactionStateManager.updateCacheCallback throws uncaught IllegalStateException on purgatory completion when metadata shifts](https://issues.apache.org/jira/browse/KAFKA-21826) | filed as a Bug, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 63 | normal? (clear steps to reproduce) | [KAFKA-21825 Deduplicate WriteTxnMarkersRequest entries per producerId and guard stale or disconnected marker completion](https://issues.apache.org/jira/browse/KAFKA-21825) | filed as a Bug, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 63 | normal? (clear steps to reproduce) | [KAFKA-21433 Group config overrides are validated against the controller's group bounds but clamped against the broker's](https://issues.apache.org/jira/browse/KAFKA-21433) | filed as a Bug, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 63 | normal? (a single bug with no special signs) | [KAFKA-17521 bootstrap-controller option buggy behavior](https://issues.apache.org/jira/browse/KAFKA-17521) | filed as a Bug, has an error log or stack trace, active in the last 2 weeks, 0 comments |
| 55 | normal? (a single bug with no special signs) | [KAFKA-21912 Invalid BROKER config values are stored when IncrementalAlterConfigs is sent directly to a controller](https://issues.apache.org/jira/browse/KAFKA-21912) | filed as a Bug, active in the last 2 weeks, 0 comments |
| 55 | hard? (concurrency or race condition) | [KAFKA-21898 Streams group: the stream thread dies if the member is fenced while a restored task fetches its committed offsets](https://issues.apache.org/jira/browse/KAFKA-21898) | filed as a Bug, active in the last 2 weeks, 0 comments |
| 55 | normal? (a single bug with no special signs) | [KAFKA-21897 Streams group: a heartbeat that reports a task in its previous role confirms the release of the task while the member still runs it](https://issues.apache.org/jira/browse/KAFKA-21897) | filed as a Bug, active in the last 2 weeks, 0 comments |
| 55 | normal? (a single bug with no special signs) | [KAFKA-21895 Streams group: a task can lose its recorded owner if the log cleaner runs during a coordinator load](https://issues.apache.org/jira/browse/KAFKA-21895) | filed as a Bug, active in the last 2 weeks, 1 comment |

Hidden: 16 are assigned, 9 are claimed, 3 have a patch or linked fix.

## Apache newcomer bugs (issues.apache.org/jira)

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> Given the above, code generated in whole or in part using AI can be contributed if the contributor ensures that:  
> from [Apache Software Foundation policy (curated)](https://www.apache.org/legal/generative-tooling.html)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 69 | easy (marked beginner by the project) | [FINERACT-2682 Bulk client import fails when a mandatory datatable is configured on the Client entity](https://issues.apache.org/jira/browse/FINERACT-2682) | filed as a Bug, labelled beginner, has steps to reproduce, active in the last 2 months |
| 65 | easy (marked beginner by the project) | [MINIFICPP-2853 ClassLoaderImpl::instantiateRaw: may leak obj if filter throws](https://issues.apache.org/jira/browse/MINIFICPP-2853) | filed as a Bug, labelled beginner, active in the last 2 weeks, 0 comments |
| 63 | easy (marked newbie by the project) | [ZEPPELIN-6592 New UI: notebook search stops handling later queries after a failed request](https://issues.apache.org/jira/browse/ZEPPELIN-6592) | filed as a Bug, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 54 | easy (marked newbie by the project) | [PHOENIX-1938 Like operator should throw proper exception when it is used with data type other then Varcahr and Char](https://issues.apache.org/jira/browse/PHOENIX-1938) | filed as a Bug, has an error log or stack trace, active in the last 2 months |
| 52 | easy (marked beginner by the project) | [FINERACT-2639 Implement office-hierarchy access checks for monetary transactions](https://issues.apache.org/jira/browse/FINERACT-2639) | filed as a Bug, labelled beginner, active in the last 6 months |
| 51 | easy (marked starter by the project) | [FLINK-41477 Overload resolution for overlapping signatures changes between JVM runs](https://issues.apache.org/jira/browse/FLINK-41477) | filed as a Bug, active in the last 2 months, 0 comments |
| 51 | easy (marked newbie by the project) | [IMPALA-15812 statestored, catalogd and admissiond fail to start with --tcmalloc_aggressive_memory_decommit=false](https://issues.apache.org/jira/browse/IMPALA-15812) | filed as a Bug, active in the last 2 months, 0 comments |
| 51 | easy (marked newbie by the project) | [IMPALA-15610 [tools] Devcontainer Aliases Hide Return Code](https://issues.apache.org/jira/browse/IMPALA-15610) | filed as a Bug, active in the last 2 months, 0 comments |
| 42 | easy (marked newbie by the project) | [IGNITE-14179 The GridDhtTxFinishFuture  has the redundant interface declaration 'GridCacheFuture<IgniteInternalTx>'](https://issues.apache.org/jira/browse/IGNITE-14179) | old claim, filed as a Bug, old claim with no PR since, ask before starting, active in the last 6 months |
| 42 | easy (marked newbie by the project) | [IGNITE-5046 TcpDiscoverySpi.toString() method miss some fields.](https://issues.apache.org/jira/browse/IGNITE-5046) | old claim, filed as a Bug, old claim with no PR since, ask before starting, active in the last 6 months |

Hidden: 9 are claimed, 8 are assigned, 8 have an open PR, 4 have a patch or linked fix.

## Firefox (bugzilla.mozilla.org)

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> AI-assisted contributions must meet the same standards of correctness, security, and maintainability as any other patch.  
> from [Firefox (Mozilla) policy (curated)](https://source.firefox.dev/docs/contributing/ai-coding.html)

> Take these only if you intend to learn and continue contributing. Fixing a large number of these with AI tools alone is counterproductive to that goal.  
> from [Firefox (Mozilla) policy (curated)](https://source.firefox.dev/docs/contributing/ai-coding.html)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 69 | easy (marked good-first-bug by the project) | [bug 2086098 [Rollout] The microsurvey's radio buttons are vertically misaligned with their corresponding labels, causing the text to appear slightly lower or higher than the centerline of the radio buttons](https://bugzilla.mozilla.org/show_bug.cgi?id=2086098) | filed as a defect, status is Confirmed, has steps to reproduce, active in the last 2 months |
| 50 | easy (marked good-first-bug by the project) | [bug 257780 title attributes added by setAttributeNS are displayed as XHTML-title whatever is there namespace](https://bugzilla.mozilla.org/show_bug.cgi?id=257780) | old claim, filed as a defect, status is Confirmed, has steps to reproduce, old claim with no PR since, ask before starting |

Hidden: 17 are not bug reports, 6 have a patch or linked fix, 1 is assigned.

## horizon (launchpad.net)

**AI policy: ai disclosure required.** AI help is allowed, but you have to say how much of the work it did.

> Material AI use is disclosed. When AI tools materially shape a contribution, that fact is recorded in the commit metadata using a machine-readable label, so the origin of the work can be understood later if questions arise.  
> from [OpenStack (OpenInfra Foundation) policy (curated)](https://openinfra.org/legal/ai-policy/)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 68 | hard? (security sensitive, clear steps to reproduce) | [bug 2160160 Cross-Site Request Forgery in switch_system_scope Session Scope Switch](https://bugs.launchpad.net/horizon/+bug/2160160) | reported as a bug, status is Confirmed, has steps to reproduce, has an error log or stack trace |
| 58 | normal? (a single bug with no special signs) | [bug 2167332 Browser receives "max_workers must be greater than zero" in Launch Instance dialog](https://bugs.launchpad.net/horizon/+bug/2167332) | reported as a bug, not triaged yet (status is Unconfirmed), has an error log or stack trace, active in the last 2 weeks |
| 50 | normal? (clear steps to reproduce) | [bug 2167165 Horizon becomes completely unusable (sidebar/logout fail to render) when the currently selected AVAILABLE_REGIONS region becomes unreachable](https://bugs.launchpad.net/horizon/+bug/2167165) | reported as a bug, not triaged yet (status is Unconfirmed), has steps to reproduce, active in the last 6 months |
| 45 | normal? (clear steps to reproduce) | [bug 2163119 Unauthenticated SSRF via unvalidated Referer header in WebSSO login](https://bugs.launchpad.net/horizon/+bug/2163119) | reported as a bug, not triaged yet (status is Unconfirmed), has steps to reproduce, active in the last 6 months |
| 42 | normal? (a single bug with no special signs) | [bug 2074128 community image inconsistency](https://bugs.launchpad.net/horizon/+bug/2074128) | reported as a bug, not triaged yet (status is Unconfirmed), active in the last 6 months, 1 comment |
| 37 | normal? (a single bug with no special signs) | [bug 2049541 User without barbican "creator" role gets "Forbidden" when creating an LB](https://bugs.launchpad.net/horizon/+bug/2049541) | reported as a bug, not triaged yet (status is Unconfirmed), active in the last 6 months |

Hidden: 33 are assigned, 1 is not a bug report.

## neutron (launchpad.net)

**AI policy: ai disclosure required.** AI help is allowed, but you have to say how much of the work it did.

> Material AI use is disclosed. When AI tools materially shape a contribution, that fact is recorded in the commit metadata using a machine-readable label, so the origin of the work can be understood later if questions arise.  
> from [OpenStack (OpenInfra Foundation) policy (curated)](https://openinfra.org/legal/ai-policy/)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 68 | easy (marked low-hanging-fruit by the project) | [bug 1863579 Unhandled error - WSREP has not yet prepared node for application use](https://bugs.launchpad.net/neutron/+bug/1863579) | reported as a bug, status is Confirmed, has an error log or stack trace, active in the last 2 weeks |
| 63 | easy (marked low-hanging-fruit by the project) | [bug 2076181 Accidentally no-allocation-pool for subnet leads to poor diagnosis of build-in dhcp service issues](https://bugs.launchpad.net/neutron/+bug/2076181) | reported as a bug, status is Confirmed, has an error log or stack trace, 2 comments |
| 61 | easy (marked low-hanging-fruit by the project) | [bug 2191499 Openstack projects still use python-neutronclient code even though it has been deprecated](https://bugs.launchpad.net/neutron/+bug/2191499) | reported as a bug, status is Triaged, active in the last 2 months, 0 comments |
| 50 | easy (marked low-hanging-fruit by the project) | [bug 2143560 Optimization: create a bulk operation for ``_create_port_security_group_binding``](https://bugs.launchpad.net/neutron/+bug/2143560) | reported as a bug, not triaged yet (status is Unconfirmed), active in the last 2 weeks, 1 comment |
| 30 | easy (marked low-hanging-fruit by the project) | [bug 2132004 [FT] Remove ``oslo_config.cfg.NotInitializedError`` error message from the output](https://bugs.launchpad.net/neutron/+bug/2132004) | reported as a bug, not triaged yet (status is Unconfirmed), quiet for over a year, 0 comments |
| 30 | easy (marked low-hanging-fruit by the project) | [bug 2030735 HA router state may be set incorrectly in the Neutron DB in some cases](https://bugs.launchpad.net/neutron/+bug/2030735) | reported as a bug, not triaged yet (status is Unconfirmed), quiet for over a year, 3 comments |

Hidden: 2 are not bug reports, 2 are assigned.

## Core (bugzilla.mozilla.org)

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> AI-assisted contributions must meet the same standards of correctness, security, and maintainability as any other patch.  
> from [Firefox (Mozilla) policy (curated)](https://source.firefox.dev/docs/contributing/ai-coding.html)

> Take these only if you intend to learn and continue contributing. Fixing a large number of these with AI tools alone is counterproductive to that goal.  
> from [Firefox (Mozilla) policy (curated)](https://source.firefox.dev/docs/contributing/ai-coding.html)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 68 | easy (marked good-first-bug by the project) | [bug 1901224 Videos pausing with bluetooth headphones (Bose 45)](https://bugzilla.mozilla.org/show_bug.cgi?id=1901224) | filed as a defect, status is Confirmed, has steps to reproduce, other people hit it too |
| 68 | easy (marked good-first-bug by the project, a mentor offered to help) | [bug 1399580 When aria-haspopup contains an unrecognized value, it should be exposed as false; not true](https://bugzilla.mozilla.org/show_bug.cgi?id=1399580) | old claim, filed as a defect, status is Confirmed, has steps to reproduce, old claim with no PR since, ask before starting |
| 65 | easy (marked good-first-bug by the project) | [bug 2013678 Typo in custom_properties.rs](https://bugzilla.mozilla.org/show_bug.cgi?id=2013678) | filed as a defect, status is Confirmed, active in the last 2 weeks, 3 comments |
| 65 | easy (marked good-first-bug by the project) | [bug 1979581 navigator.maxTouchPoints incorrectly returns 256 on a desktop](https://bugzilla.mozilla.org/show_bug.cgi?id=1979581) | filed as a defect, status is Confirmed, has steps to reproduce, other people hit it too |
| 63 | easy (marked good-first-bug by the project) | [bug 1976403 YouTube videos intermittently looping (playing from the start on reaching end of video)](https://bugzilla.mozilla.org/show_bug.cgi?id=1976403) | filed as a defect, status is Confirmed, has steps to reproduce, other people hit it too |
| 63 | easy (marked good-first-bug by the project) | [bug 1509860 Webm clusters ignored with mediasource API](https://bugzilla.mozilla.org/show_bug.cgi?id=1509860) | filed as a defect, status is Confirmed, has steps to reproduce, other people hit it too |
| 60 | easy (marked good-first-bug by the project, a mentor offered to help) | [bug 1849260 role="button" only with aria-haspopup="true" or aria-haspopup="menu" should resolve in IA2 ROLE_SYSTEM_BUTTONMENU](https://bugzilla.mozilla.org/show_bug.cgi?id=1849260) | filed as a defect, status is Confirmed, active in the last 2 weeks, has a mentor |
| 57 | easy (marked good-first-bug by the project) | [bug 1978074 `navigator.serviceWorker` is available on blob worker on Firefox but not on Chrome](https://bugzilla.mozilla.org/show_bug.cgi?id=1978074) | filed as a defect, status is Confirmed, active in the last 6 months, 2 comments |
| 57 | easy (marked good-first-bug by the project) | [bug 659201 globalCompositeOperation not applied when draw made with degenerate non-invertible transform](https://bugzilla.mozilla.org/show_bug.cgi?id=659201) | filed as a defect, status is Confirmed, active in the last 6 months, 3 comments |
| 55 | easy (marked good-first-bug by the project) | [bug 1890466 EmailInputType::PunycodeEncodeEmailAddress does not check for hyphen](https://bugzilla.mozilla.org/show_bug.cgi?id=1890466) | filed as a defect, status is Confirmed, 2 comments |

Hidden: 57 are not bug reports, 16 have a patch or linked fix, 5 are claimed, 2 are closed off by labels.

## inkscape/inbox (gitlab.com)

**AI policy: no ai policy found.** Nothing about AI was found in the contribution docs. Read them anyway.

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 63 | normal? (clear steps to reproduce, a crash in one known place) | [#14183 Inkscape 1.5 alpha crashes instantly on Ubuntu 24.04 [Inkscape-5ebced1.AppImage]](https://gitlab.com/inkscape/inbox/-/work_items/14183) | labelled crash, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 63 | normal? (clear steps to reproduce, a crash in one known place) | [#14182 Inkscape 1.4.4 crashes on exit on MacOS Sequoia](https://gitlab.com/inkscape/inbox/-/work_items/14182) | labelled crash, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 63 | normal? (clear steps to reproduce, a crash in one known place) | [#13901 1.5dev: crash on save in macOS](https://gitlab.com/inkscape/inbox/-/work_items/13901) | labelled crash, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 53 | normal? (clear steps to reproduce) | [#14189 Inkscape 1.5 alpha build doesn't change text's gradient actively when colours are selected.](https://gitlab.com/inkscape/inbox/-/work_items/14189) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#14188 Trace Bitmap → Pixel art (Voronoi) — UI unresponsive for 50+ hours during path insertion](https://gitlab.com/inkscape/inbox/-/work_items/14188) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (regression, may need bisecting, clear steps to reproduce) | [#14187 Regression: Some emoji no longer render in 1.5 w/ Noto Color Emoji](https://gitlab.com/inkscape/inbox/-/work_items/14187) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 2 comments |
| 53 | normal? (clear steps to reproduce, a crash in one known place) | [#14186 Mirror line remains visible after path is undone and causes a crash](https://gitlab.com/inkscape/inbox/-/work_items/14186) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#14185 Paste Style does not remove markers](https://gitlab.com/inkscape/inbox/-/work_items/14185) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#14181 Default "Show dots instead of lines" preference is ignored when creating rectangular grids](https://gitlab.com/inkscape/inbox/-/work_items/14181) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#14176 Floating dock window does not remember its size and position across sessions on a second monitor](https://gitlab.com/inkscape/inbox/-/work_items/14176) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 1 comment |

Hidden: 9 are not bug reports, 2 are closed off by labels.

Note: comments were not read (this GitLab shows them only with a token), so claims may be missed.

## GNOME/gnome-text-editor (gitlab.gnome.org)

**AI policy: no ai policy found.** Nothing about AI was found in the contribution docs. Read them anyway.

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 58 | hard? (performance work, needs profiling, protocol or networking internals) | [#842 Slow startup when opening a previous file on a SMB network that is no longer accessible.](https://gitlab.gnome.org/GNOME/gnome-text-editor/-/work_items/842) | filed with a bug template, maintainers marked it Not Reproducible, has steps to reproduce, 3 comments |
| 53 | normal? (clear steps to reproduce) | [#885 On-screen accessibility keyboard no longer appears when focusing the text editor](https://gitlab.gnome.org/GNOME/gnome-text-editor/-/work_items/885) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#884 Unexpected Save Changes dialog](https://gitlab.gnome.org/GNOME/gnome-text-editor/-/work_items/884) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 2 comments |
| 45 | normal? (hard to reproduce, clear steps to reproduce) | [#874 Tabs sometimes break monospace-ness](https://gitlab.gnome.org/GNOME/gnome-text-editor/-/work_items/874) | filed with a bug template, has steps to reproduce, active in the last 6 months, 0 comments |
| 45 | easy? (small text, docs or message change, clear steps to reproduce) | [#862 "Invalid byte sequence in conversion input" false positive on valid UTF-16LE file; wrong error message shown, then partial content displayed anyway](https://gitlab.gnome.org/GNOME/gnome-text-editor/-/work_items/862) | filed with a bug template, has steps to reproduce, active in the last 6 months, 3 comments |
| 43 | normal? (clear steps to reproduce) | [#857 remote files are not highlighted after restoring session](https://gitlab.gnome.org/GNOME/gnome-text-editor/-/work_items/857) | filed with a bug template, has steps to reproduce, 0 comments |
| 43 | normal? (protocol or networking internals, clear steps to reproduce) | [#852 disconnecting from a network-mounted location shows "File has changed on disk" on open files from that location](https://gitlab.gnome.org/GNOME/gnome-text-editor/-/work_items/852) | filed with a bug template, has steps to reproduce, 0 comments |
| 43 | easy (marked 4. Newcomers by the project) | [#821 Switching encoding does nothing](https://gitlab.gnome.org/GNOME/gnome-text-editor/-/work_items/821) | filed with a bug template, labelled 4. Help Wanted, has steps to reproduce, quiet for over a year |
| 43 | easy (marked 4. Newcomers by the project) | [#455 --ignore-session has no effect, including when implied by --standalone](https://gitlab.gnome.org/GNOME/gnome-text-editor/-/work_items/455) | filed with a bug template, has steps to reproduce, 0 comments |
| 40 | easy (marked 4. Newcomers by the project) | [#330 Text Editor is not offering to save file using admin:// when access::can-write is FALSE](https://gitlab.gnome.org/GNOME/gnome-text-editor/-/work_items/330) | labelled 1. Bug, labelled 4. Help Wanted, quiet for over a year |

Hidden: 14 are not bug reports, 3 have an open PR.

Note: comments were not read (this GitLab shows them only with a token), so claims may be missed.

## GNOME/gnome-calendar (gitlab.gnome.org)

**AI policy: forbids ai.** The project asks for contributions made without AI tools.

> This project does not allow contributions generated by large languages models (LLMs) and chatbots.  
> from [CONTRIBUTING.md line 37](https://gitlab.gnome.org/GNOME/gnome-calendar/-/blob/main/CONTRIBUTING.md#L37)

> This ban of AI generated content applies to all parts of the projects, including, but not limited to, code, documentation, issues, and artworks.  
> from [CONTRIBUTING.md line 42](https://gitlab.gnome.org/GNOME/gnome-calendar/-/blob/main/CONTRIBUTING.md#L42)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 55 | easy (marked 4. Newcomers by the project) | [#1632 Batch-importing thousands of events from an .ics file is slow — don't try to show them individually in the importer dialog](https://gitlab.gnome.org/GNOME/gnome-calendar/-/work_items/1632) | labelled 1. Bug, has steps to reproduce, active in the last 6 months, 0 comments |
| 55 | easy (marked 4. Newcomers by the project) | [#1625 Crash on touchscreen pinch zoom out or when week view's timetable hits bottom edge while scrolling up due to a ranged touchscreen selection](https://gitlab.gnome.org/GNOME/gnome-calendar/-/work_items/1625) | labelled 1. Bug, has steps to reproduce, active in the last 6 months, 0 comments |
| 54 | easy (marked 4. Newcomers by the project) | [#1201 Fast Scrolling is Slower than Slow Scrolling](https://gitlab.gnome.org/GNOME/gnome-calendar/-/work_items/1201) | labelled 1. Bug, has steps to reproduce, active in the last 2 months |
| 51 | easy (marked 4. Newcomers by the project) | [#1638 When converting a time-based event to all-day, reminders / alarms notifications are not reset / unset](https://gitlab.gnome.org/GNOME/gnome-calendar/-/work_items/1638) | labelled 1. Bug, active in the last 2 months, 0 comments |
| 47 | easy (marked 4. Newcomers by the project) | [#1629 Dynamically adjust the display of week numbers in minicalendar widget in sidebar and mobile agenda view when the desktop setting changes](https://gitlab.gnome.org/GNOME/gnome-calendar/-/work_items/1629) | labelled 1. Bug, active in the last 6 months, 0 comments |
| 47 | easy (marked 4. Newcomers by the project) | [#1188 Google Meet videoconferencing event metadata in description does not get cut out at the correct separator location for popover and details tooltip](https://gitlab.gnome.org/GNOME/gnome-calendar/-/work_items/1188) | labelled 1. Bug, active in the last 6 months, 2 comments |
| 42 | easy (marked 4. Newcomers by the project) | [#278 In week view, converting an all-day event into a time-based event with drag and drop doesn't work properly](https://gitlab.gnome.org/GNOME/gnome-calendar/-/work_items/278) | labelled 1. Bug, active in the last 6 months |

Hidden: 25 are not bug reports, 4 have an open PR, 4 are assigned.

Note: comments were not read (this GitLab shows them only with a token), so claims may be missed.

## Codeberg/pages-server (codeberg.org)

**AI policy: no ai policy found.** Nothing about AI was found in the contribution docs. Read them anyway.

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 51 | normal? (a single bug with no special signs) | [#272 HSTS preventing branch.repo.user.domain.tld subdomains from being accessed without custom domain](https://codeberg.org/Codeberg/pages-server/issues/272) | labelled bug, active in the last 2 months, 3 comments |
| 49 | normal? (clear steps to reproduce) | [#559 Conditional requests are ignored: If-None-Match and If-Modified-Since always return 200 with the full body](https://codeberg.org/Codeberg/pages-server/issues/559) | filed with a bug template, has steps to reproduce, active in the last 2 months, 1 comment |
| 45 | normal? (open for 3 years) | [#203 MIME types work not as expected](https://codeberg.org/Codeberg/pages-server/issues/203) | labelled bug, 0 comments |
| 43 | normal? (clear steps to reproduce) | [#540 Underscores in URLs based on usernames](https://codeberg.org/Codeberg/pages-server/issues/540) | filed with a bug template, has steps to reproduce, 0 comments |
| 40 | normal? (a single bug with no special signs) | [#298 Do not redirect when appending .html to path](https://codeberg.org/Codeberg/pages-server/issues/298) | labelled bug |
| 35 | normal? (a single bug with no special signs) | [#386 Fix sequence of branches](https://codeberg.org/Codeberg/pages-server/issues/386) | labelled bug, quiet for over a year, 1 comment |
| 28 | easy? (small text, docs or message change, clear steps to reproduce) | [#509 Pages Documentation Wrong](https://codeberg.org/Codeberg/pages-server/issues/509) | title describes a bug, has steps to reproduce, quiet for over a year, 0 comments |
| 25 | normal? (a single bug with no special signs) | [#495 Setting `ACME_API` to `https://acme.mock.directory` is failing.](https://codeberg.org/Codeberg/pages-server/issues/495) | title describes a bug |
| 25 | normal? (protocol or networking internals) | [#477 [Project-Site/APEX-Domain] SSL connection to custom subdomain (www) fails](https://codeberg.org/Codeberg/pages-server/issues/477) | title describes a bug |
| 25 | normal? (a single bug with no special signs) | [#476 Rewriting doesn't work (as expected?)](https://codeberg.org/Codeberg/pages-server/issues/476) | filed with a bug template, quiet for over a year, 0 comments |

Hidden: 25 are not bug reports, 1 is locked.
