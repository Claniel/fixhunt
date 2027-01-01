# fixhunt report

Generated 2027-01-01 by fixhunt 0.2.0 for the newcomers preset. 185 issues worth a look in 13 projects.

Scores and AI policy labels are a starting point. Open the issue and the contribution guide before you start.

Difficulty with a ? is an estimate from the issue text. Without it, the project set the level with a label, keyword or tag.

| Project | AI policy | Merged from outside (90 days) | Easy | Normal | Hard |
|---|---|---|---|---|---|
| [forgejo/forgejo (codeberg.org)](#forgejoforgejo-codebergorg) | Forbids AI | 29 (all) | 19 | 0 | 0 |
| [Apache newcomer bugs (issues.apache.org/jira)](#apache-newcomer-bugs-issuesapacheorgjira) | AI allowed with rules |  | 8 | 0 | 0 |
| [Core (bugzilla.mozilla.org)](#core-bugzillamozillaorg) | AI allowed with rules |  | 21 | 0 | 0 |
| [okular (bugs.kde.org)](#okular-bugskdeorg) | No AI policy found |  | 1 | 25 | 1 |
| [KAFKA (issues.apache.org/jira)](#kafka-issuesapacheorgjira) | AI allowed with rules |  | 0 | 24 | 1 |
| [Firefox (bugzilla.mozilla.org)](#firefox-bugzillamozillaorg) | AI allowed with rules |  | 2 | 0 | 0 |
| [KDE junior jobs (bugs.kde.org)](#kde-junior-jobs-bugskdeorg) | No AI policy found |  | 8 | 0 | 0 |
| [horizon (launchpad.net)](#horizon-launchpadnet) | AI disclosure required |  | 0 | 5 | 1 |
| [neutron (launchpad.net)](#neutron-launchpadnet) | AI disclosure required |  | 6 | 0 | 0 |
| [GNOME/gnome-calendar (gitlab.gnome.org)](#gnomegnome-calendar-gitlabgnomeorg) | Forbids AI | 36 (all) | 6 | 0 | 0 |
| [inkscape/inbox (gitlab.com)](#inkscapeinbox-gitlabcom) | No AI policy found | 0 (all) | 3 | 25 | 0 |
| [GNOME/gnome-text-editor (gitlab.gnome.org)](#gnomegnome-text-editor-gitlabgnomeorg) | No AI policy found | 7 (all) | 4 | 11 | 1 |
| [Codeberg/pages-server (codeberg.org)](#codebergpages-server-codebergorg) | No AI policy found | 0 (all) | 1 | 12 | 0 |

## forgejo/forgejo (codeberg.org)

**AI policy: forbids ai.** The project asks for contributions made without AI tools.

> Forgejo does not accept any works (code, documentation, ...) that are partially or fully authored by coding agents or similar software based on large language models (LLM), diffusion models, or similar technology (often called "AI").  
> from [CONTRIBUTING.md line 7](https://codeberg.org/forgejo/forgejo/src/branch/forgejo/CONTRIBUTING.md#L7)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 88 | easy (marked good first issue by the project) | [#15127 bug: API: DELETE /repos/{owner}/{repo}/issues/{index}/labels/{id} returns 422 for an organization label given by id](https://codeberg.org/forgejo/forgejo/issues/15127) | labelled bug/confirmed, maintainers marked it bug/confirmed, labelled good first issue, has steps to reproduce |
| 84 | easy (marked good first issue by the project) | [#14742 bug: nil pointer panic in viewPullFiles when the client disconnects on a merged PR's commit page](https://codeberg.org/forgejo/forgejo/issues/14742) | labelled bug/confirmed, maintainers marked it bug/confirmed, labelled good first issue, has steps to reproduce |
| 80 | easy (marked good first issue by the project) | [#14727 bug: ACCOUNT_LINKING auto not possible with 2FA on login](https://codeberg.org/forgejo/forgejo/issues/14727) | labelled bug/confirmed, maintainers marked it bug/confirmed, labelled good first issue, active in the last 2 weeks |
| 80 | easy (marked good first issue by the project) | [#10215 bug: Rootless Docker image does not respect FORGEJO_WORK_DIR](https://codeberg.org/forgejo/forgejo/issues/10215) | labelled bug/confirmed, maintainers marked it bug/confirmed, labelled good first issue, has steps to reproduce |
| 76 | easy (marked good first issue by the project) | [#14242 bug: When deleting a repository, if the value entered in the confirmation string is incorrect, the name up at the top of the settings page is incorrectly highlighted as the problem](https://codeberg.org/forgejo/forgejo/issues/14242) | labelled bug/confirmed, maintainers marked it bug/confirmed, labelled good first issue, active in the last 2 months |
| 72 | easy (marked good first issue by the project) | [#14402 bug: log_test.go tests complain about Colorize flag when go test is run from the terminal](https://codeberg.org/forgejo/forgejo/issues/14402) | labelled bug/confirmed, maintainers marked it bug/confirmed, labelled good first issue, active in the last 6 months |
| 71 | easy (marked good first issue by the project) | [#13969 bug: invalid user mapping in commit filter](https://codeberg.org/forgejo/forgejo/issues/13969) | labelled bug/confirmed, maintainers marked it bug/confirmed, labelled good first issue, active in the last 2 months |
| 70 | easy (marked good first issue by the project) | [#12198 bug: "Search runners" filter is reset when runner is deleted](https://codeberg.org/forgejo/forgejo/issues/12198) | labelled bug/confirmed, maintainers marked it bug/confirmed, labelled good first issue, 1 comment |
| 70 | easy (marked good first issue by the project) | [#12017 bug: Checkbox gets over Arabic Text in Issues Description](https://codeberg.org/forgejo/forgejo/issues/12017) | labelled bug/confirmed, maintainers marked it bug/confirmed, labelled good first issue, 2 comments |
| 70 | easy (marked good first issue by the project) | [#11861 bug: Fatal crash in dump on new installation without repositories (11.0.11 LTS)](https://codeberg.org/forgejo/forgejo/issues/11861) | labelled bug/confirmed, maintainers marked it bug/confirmed, labelled good first issue, 0 comments |

Hidden: 18 are not bug reports, 2 have an open PR, 1 is claimed.

## Apache newcomer bugs (issues.apache.org/jira)

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> Given the above, code generated in whole or in part using AI can be contributed if the contributor ensures that:  
> from [Apache Software Foundation policy (curated)](https://www.apache.org/legal/generative-tooling.html)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 81 | easy (marked beginner by the project) | [FINERACT-3820 Group loan with a linked savings account fails with HTTP 500 because clientId is null](https://issues.apache.org/jira/browse/FINERACT-3820) | filed as a Bug, labelled beginner, has steps to reproduce, has an error log or stack trace |
| 73 | easy (marked beginner by the project) | [FINERACT-3811 Loan collateral: value and description are lost on create, and type and value are ignored on update](https://issues.apache.org/jira/browse/FINERACT-3811) | filed as a Bug, labelled beginner, has steps to reproduce, active in the last 2 weeks |
| 65 | easy (marked beginner by the project) | [MINIFICPP-2853 ClassLoaderImpl::instantiateRaw: may leak obj if filter throws](https://issues.apache.org/jira/browse/MINIFICPP-2853) | filed as a Bug, labelled beginner, active in the last 2 weeks, 0 comments |
| 54 | easy (marked newbie by the project) | [PHOENIX-1938 Like operator should throw proper exception when it is used with data type other then Varcahr and Char](https://issues.apache.org/jira/browse/PHOENIX-1938) | filed as a Bug, has an error log or stack trace, active in the last 2 months |
| 51 | easy (marked newbie by the project) | [IMPALA-15812 statestored, catalogd and admissiond fail to start with --tcmalloc_aggressive_memory_decommit=false](https://issues.apache.org/jira/browse/IMPALA-15812) | filed as a Bug, active in the last 2 months, 0 comments |
| 47 | easy (marked newbie by the project) | [IMPALA-15610 [tools] Devcontainer Aliases Hide Return Code](https://issues.apache.org/jira/browse/IMPALA-15610) | filed as a Bug, active in the last 6 months, 0 comments |
| 42 | easy (marked newbie by the project) | [IGNITE-14179 The GridDhtTxFinishFuture  has the redundant interface declaration 'GridCacheFuture<IgniteInternalTx>'](https://issues.apache.org/jira/browse/IGNITE-14179) | old claim, filed as a Bug, old claim with no PR since, ask before starting, active in the last 6 months |
| 42 | easy (marked newbie by the project) | [IGNITE-5046 TcpDiscoverySpi.toString() method miss some fields.](https://issues.apache.org/jira/browse/IGNITE-5046) | old claim, filed as a Bug, old claim with no PR since, ask before starting, active in the last 6 months |

Hidden: 11 have an open PR, 10 are claimed, 7 are assigned, 4 have a patch or linked fix.

## Core (bugzilla.mozilla.org)

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> AI-assisted contributions must meet the same standards of correctness, security, and maintainability as any other patch.  
> from [Firefox (Mozilla) policy (curated)](https://source.firefox.dev/docs/contributing/ai-coding.html)

> Take these only if you intend to learn and continue contributing. Fixing a large number of these with AI tools alone is counterproductive to that goal.  
> from [Firefox (Mozilla) policy (curated)](https://source.firefox.dev/docs/contributing/ai-coding.html)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 81 | easy (marked good-first-bug by the project) | [bug 2111174 Memory/table limits should be parsed / validated as u64](https://bugzilla.mozilla.org/show_bug.cgi?id=2111174) | filed as a defect, status is Confirmed, has steps to reproduce, has an error log or stack trace |
| 73 | easy (marked good-first-bug by the project, a mentor offered to help) | [bug 2107885 Shorthand properties do not collapse calc(NaN) values](https://bugzilla.mozilla.org/show_bug.cgi?id=2107885) | filed as a defect, status is Confirmed, has steps to reproduce, active in the last 2 weeks |
| 73 | easy (marked good-first-bug by the project, a mentor offered to help) | [bug 2106873 servo_arc: Arc::<HeaderSlice>::from_header_and_iter_alloc writes the slice items through a pointer limited to the fixed-size prefix (Miri, Stacked Borrows)](https://bugzilla.mozilla.org/show_bug.cgi?id=2106873) | filed as a defect, status is Confirmed, has steps to reproduce, active in the last 2 weeks |
| 73 | easy (marked good-first-bug by the project, a mentor offered to help) | [bug 2106863 servo_arc: ArcUnion::drop writes the refcount through a pointer derived from &T (Miri, Tree Borrows)](https://bugzilla.mozilla.org/show_bug.cgi?id=2106863) | filed as a defect, status is Confirmed, has steps to reproduce, active in the last 2 weeks |
| 68 | easy (marked good-first-bug by the project) | [bug 1901224 Videos pausing with bluetooth headphones (Bose 45)](https://bugzilla.mozilla.org/show_bug.cgi?id=1901224) | filed as a defect, status is Confirmed, has steps to reproduce, other people hit it too |
| 68 | easy (marked good-first-bug by the project, a mentor offered to help) | [bug 1399580 When aria-haspopup contains an unrecognized value, it should be exposed as false; not true](https://bugzilla.mozilla.org/show_bug.cgi?id=1399580) | old claim, filed as a defect, status is Confirmed, has steps to reproduce, old claim with no PR since, ask before starting |
| 65 | easy (marked good-first-bug by the project) | [bug 1979581 navigator.maxTouchPoints incorrectly returns 256 on a desktop](https://bugzilla.mozilla.org/show_bug.cgi?id=1979581) | filed as a defect, status is Confirmed, has steps to reproduce, other people hit it too |
| 63 | easy (marked good-first-bug by the project) | [bug 1976403 YouTube videos intermittently looping (playing from the start on reaching end of video)](https://bugzilla.mozilla.org/show_bug.cgi?id=1976403) | filed as a defect, status is Confirmed, has steps to reproduce, other people hit it too |
| 63 | easy (marked good-first-bug by the project) | [bug 1509860 Webm clusters ignored with mediasource API](https://bugzilla.mozilla.org/show_bug.cgi?id=1509860) | filed as a defect, status is Confirmed, has steps to reproduce, other people hit it too |
| 61 | easy (marked good-first-bug by the project) | [bug 2013678 Typo in custom_properties.rs](https://bugzilla.mozilla.org/show_bug.cgi?id=2013678) | filed as a defect, status is Confirmed, active in the last 2 months, 3 comments |

Hidden: 57 are not bug reports, 15 have a patch or linked fix, 5 are claimed, 2 are closed off by labels.

## okular (bugs.kde.org)

**AI policy: no ai policy found.** Nothing about AI was found in the contribution docs. Read them anyway.

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 78 | normal? (clear steps to reproduce) | [bug 525106 PDF file shows up as black with corrupted graphics](https://bugs.kde.org/show_bug.cgi?id=525106) | filed as a bug, status is Confirmed, has steps to reproduce, other people hit it too |
| 73 | normal? (clear steps to reproduce) | [bug 529292 Okular triggers systemd automount units if history file is located on an automount](https://bugs.kde.org/show_bug.cgi?id=529292) | filed as a bug, status is Confirmed, has steps to reproduce, other people hit it too |
| 73 | normal? (clear steps to reproduce, open for 8 years) | [bug 398113 Go to page links work erratically](https://bugs.kde.org/show_bug.cgi?id=398113) | filed as a bug, maintainers marked it triaged, has steps to reproduce, active in the last 2 weeks |
| 68 | normal? (clear steps to reproduce, open for 5 years) | [bug 436861 Window for Text Comments is to small](https://bugs.kde.org/show_bug.cgi?id=436861) | filed as a bug, status is Confirmed, has steps to reproduce, active in the last 2 weeks |
| 68 | normal? (clear steps to reproduce, open for 5 years) | [bug 434639 PDF form bug: dropdown form field not filled unless changed](https://bugs.kde.org/show_bug.cgi?id=434639) | filed as a bug, status is Confirmed, has steps to reproduce, active in the last 2 weeks |
| 65 | normal? (open for 18 years) | [bug 155475 stored reviews not visible in djvu documents](https://bugs.kde.org/show_bug.cgi?id=155475) | filed as a bug, status is Confirmed, other people hit it too, active in the last 2 weeks |
| 63 | normal? (clear steps to reproduce) | [bug 516632 Okular does not open PDF files in mounted cifs file system.](https://bugs.kde.org/show_bug.cgi?id=516632) | filed as a bug, not triaged yet (status is Unconfirmed), has steps to reproduce, other people hit it too |
| 63 | normal? (clear steps to reproduce, 19 comments, long thread) | [bug 471796 pdf with forms does not handle special characters](https://bugs.kde.org/show_bug.cgi?id=471796) | filed as a bug, status is Confirmed, has steps to reproduce, other people hit it too |
| 63 | normal? (clear steps to reproduce, 19 comments, long thread) | [bug 443882 popup menu of highlighted text does not appear on right click in text selection mode](https://bugs.kde.org/show_bug.cgi?id=443882) | filed as a bug, status is Confirmed, has steps to reproduce, other people hit it too |
| 58 | normal? (clear steps to reproduce) | [bug 531079 PDF signature issued by AC FNMT Usuarios reports "cryptographically invalid" and unverified in Okular despite valid AutoFirma check](https://bugs.kde.org/show_bug.cgi?id=531079) | filed as a bug, not triaged yet (status is Unconfirmed), has steps to reproduce, active in the last 2 weeks |

Hidden: 7 are not bug reports, 4 are assigned, 2 are claimed.

## KAFKA (issues.apache.org/jira)

**AI policy: ai allowed with rules.** AI help is allowed if you review, understand and test the work yourself.

> Given the above, code generated in whole or in part using AI can be contributed if the contributor ensures that:  
> from [Apache Software Foundation policy (curated)](https://www.apache.org/legal/generative-tooling.html)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 71 | normal? (clear steps to reproduce) | [KAFKA-21976 FeatureControlManager.updateFeatures persists kraft.version upgrade before validating remaining features in the batch](https://issues.apache.org/jira/browse/KAFKA-21976) | filed as a Bug, has steps to reproduce, has an error log or stack trace, active in the last 2 weeks |
| 71 | normal? (clear steps to reproduce) | [KAFKA-21975 OffsetControlManager stores transactionStartOffset as a plain long instead of TimelineLong, causing standby replay failure on failover and premature lastStableOffset advancement](https://issues.apache.org/jira/browse/KAFKA-21975) | filed as a Bug, has steps to reproduce, has an error log or stack trace, active in the last 2 weeks |
| 71 | normal? (clear steps to reproduce) | [KAFKA-21974 CoordinatorTimerImpl retries after cancelAll without a closed check, allowing failed timers from an unloaded partition to append stale records into a reloaded coordinator](https://issues.apache.org/jira/browse/KAFKA-21974) | filed as a Bug, has steps to reproduce, has an error log or stack trace, active in the last 2 weeks |
| 71 | normal? (concurrency or race condition, clear steps to reproduce) | [KAFKA-21973 RemoteLogMetadataCache updates leaderEpochEntries before idToSegmentMetadata, causing concurrent RemoteResourceNotFoundException and fetches missing customMetadata](https://issues.apache.org/jira/browse/KAFKA-21973) | filed as a Bug, has steps to reproduce, has an error log or stack trace, active in the last 2 weeks |
| 71 | normal? (clear steps to reproduce) | [KAFKA-21972 ConsumerTask leaves stale initialized RemoteLogMetadataCache entries after stopping the last or a zero-record partition, causing returning leaders to advance logStartOffset past live remote segments](https://issues.apache.org/jira/browse/KAFKA-21972) | filed as a Bug, has steps to reproduce, has an error log or stack trace, active in the last 2 weeks |
| 71 | normal? (clear steps to reproduce) | [KAFKA-21971 RLMCopyTask publishes COPY_SEGMENT_FINISHED before updating highestOffsetInRemoteStorage, allowing RLMExpirationTask to double-count the segment and delete in-retention remote data](https://issues.apache.org/jira/browse/KAFKA-21971) | filed as a Bug, has steps to reproduce, has an error log or stack trace, active in the last 2 weeks |
| 63 | normal? (clear steps to reproduce) | [KAFKA-21963 Share group with read_committed stops consuming a partition after a large aborted transaction](https://issues.apache.org/jira/browse/KAFKA-21963) | filed as a Bug, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 63 | normal? (clear steps to reproduce, open for 4 years) | [KAFKA-13994 Incorrect quota calculation due to a bug](https://issues.apache.org/jira/browse/KAFKA-13994) | filed as a Bug, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 63 | normal? (open for 4 years) | [KAFKA-13993 Large log.cleaner.buffer.size config breaks Kafka Broker](https://issues.apache.org/jira/browse/KAFKA-13993) | filed as a Bug, has an error log or stack trace, active in the last 2 weeks, 0 comments |
| 63 | normal? (clear steps to reproduce, open for 6 years) | [KAFKA-9710 Windows kafka-server-start.bat script fails when Kafka is located in path with whitespace ](https://issues.apache.org/jira/browse/KAFKA-9710) | filed as a Bug, has steps to reproduce, active in the last 2 weeks, 0 comments |

Hidden: 13 are assigned, 2 are claimed.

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

Hidden: 16 are not bug reports, 6 have a patch or linked fix, 1 is assigned.

## KDE junior jobs (bugs.kde.org)

**AI policy: no ai policy found.** Nothing about AI was found in the contribution docs. Read them anyway.

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 69 | easy (marked junior-jobs by the project) | [bug 526784 Dolphin doesn’t remember open tabs with multiple instances when the second instance is closed and reopened](https://bugs.kde.org/show_bug.cgi?id=526784) | labelled regression, status is Confirmed, has steps to reproduce, other people hit it too |
| 69 | easy (marked junior-jobs by the project) | [bug 522959 Applets/widgets can unexpectedly be moved across displays using a global shortcut](https://bugs.kde.org/show_bug.cgi?id=522959) | filed as a bug, status is Confirmed, has steps to reproduce, other people hit it too |
| 69 | easy (marked junior-jobs by the project) | [bug 505714 Way to delete an environment variable is unclear](https://bugs.kde.org/show_bug.cgi?id=505714) | filed as a bug, status is Confirmed, has steps to reproduce, other people hit it too |
| 69 | easy (marked junior-jobs by the project) | [bug 364598 Environment variables are not expanded while debugging the same way as while running](https://bugs.kde.org/show_bug.cgi?id=364598) | filed as a bug, status is Confirmed, has steps to reproduce, active in the last 2 months |
| 65 | easy (marked junior-jobs by the project) | [bug 509066 Flathub screenshot images show background color and a second shadow](https://bugs.kde.org/show_bug.cgi?id=509066) | filed as a bug, status is Confirmed, has steps to reproduce, other people hit it too |
| 61 | easy (marked junior-jobs by the project) | [bug 386103 Frame stack depth hard coded to 20](https://bugs.kde.org/show_bug.cgi?id=386103) | filed as a bug, status is Confirmed, active in the last 2 months, 2 comments |
| 57 | easy (marked junior-jobs by the project) | [bug 482242 Displayed checksum length should be limited](https://bugs.kde.org/show_bug.cgi?id=482242) | filed as a bug, status is Confirmed, active in the last 6 months, 2 comments |
| 57 | easy (marked junior-jobs by the project) | [bug 443097 Export GUI: Ugly gaps between GUI elements with certain board layouts.](https://bugs.kde.org/show_bug.cgi?id=443097) | filed as a bug, status is Confirmed, other people hit it too, active in the last 6 months |

Hidden: 23 are not bug reports, 8 are assigned, 1 is claimed.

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
| 50 | easy (marked low-hanging-fruit by the project) | [bug 2143560 Optimization: create a bulk operation for ``_create_port_security_group_binding``](https://bugs.launchpad.net/neutron/+bug/2143560) | reported as a bug, not triaged yet (status is Unconfirmed), active in the last 2 weeks, 2 comments |
| 30 | easy (marked low-hanging-fruit by the project) | [bug 2132004 [FT] Remove ``oslo_config.cfg.NotInitializedError`` error message from the output](https://bugs.launchpad.net/neutron/+bug/2132004) | reported as a bug, not triaged yet (status is Unconfirmed), quiet for over a year, 0 comments |
| 30 | easy (marked low-hanging-fruit by the project) | [bug 2030735 HA router state may be set incorrectly in the Neutron DB in some cases](https://bugs.launchpad.net/neutron/+bug/2030735) | reported as a bug, not triaged yet (status is Unconfirmed), quiet for over a year, 3 comments |

Hidden: 2 are assigned, 1 is not a bug report.

## GNOME/gnome-calendar (gitlab.gnome.org)

**AI policy: forbids ai.** The project asks for contributions made without AI tools.

> This project does not allow contributions generated by large languages models (LLMs) and chatbots.  
> from [CONTRIBUTING.md line 37](https://gitlab.gnome.org/GNOME/gnome-calendar/-/blob/main/CONTRIBUTING.md#L37)

> This ban of AI generated content applies to all parts of the projects, including, but not limited to, code, documentation, issues, and artworks.  
> from [CONTRIBUTING.md line 42](https://gitlab.gnome.org/GNOME/gnome-calendar/-/blob/main/CONTRIBUTING.md#L42)

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 63 | easy (marked 4. Newcomers by the project) | [#963 Wrong mouse cursor types when dragging an empty area to add an event, or when dragging an event to move it](https://gitlab.gnome.org/GNOME/gnome-calendar/-/work_items/963) | labelled 1. Bug, has steps to reproduce, active in the last 2 weeks, 2 comments |
| 55 | easy (marked 4. Newcomers by the project) | [#1632 Batch-importing thousands of events from an .ics file is slow — don't try to show them individually in the importer dialog](https://gitlab.gnome.org/GNOME/gnome-calendar/-/work_items/1632) | labelled 1. Bug, has steps to reproduce, active in the last 6 months, 0 comments |
| 51 | easy (marked 4. Newcomers by the project) | [#1638 When converting a time-based event to all-day, reminders / alarms notifications are not reset / unset](https://gitlab.gnome.org/GNOME/gnome-calendar/-/work_items/1638) | labelled 1. Bug, active in the last 2 months, 0 comments |
| 47 | easy (marked 4. Newcomers by the project) | [#1629 Dynamically adjust the display of week numbers in minicalendar widget in sidebar and mobile agenda view when the desktop setting changes](https://gitlab.gnome.org/GNOME/gnome-calendar/-/work_items/1629) | labelled 1. Bug, active in the last 6 months, 0 comments |
| 47 | easy (marked 4. Newcomers by the project) | [#1188 Google Meet videoconferencing event metadata in description does not get cut out at the correct separator location for popover and details tooltip](https://gitlab.gnome.org/GNOME/gnome-calendar/-/work_items/1188) | labelled 1. Bug, active in the last 6 months, 2 comments |
| 42 | easy (marked 4. Newcomers by the project) | [#278 In week view, converting an all-day event into a time-based event with drag and drop doesn't work properly](https://gitlab.gnome.org/GNOME/gnome-calendar/-/work_items/278) | labelled 1. Bug, active in the last 6 months |

Hidden: 25 are not bug reports, 5 are assigned, 4 have an open PR.

Note: comments were not read (this GitLab shows them only with a token), so claims may be missed.

## inkscape/inbox (gitlab.com)

**AI policy: no ai policy found.** Nothing about AI was found in the contribution docs. Read them anyway.

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 63 | normal? (clear steps to reproduce, a crash in one known place) | [#14214 Error on launch attempt ** INFO (recursed): found resource file 'dialog-crash.glade' in system directory](https://gitlab.com/inkscape/inbox/-/work_items/14214) | labelled crash, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 63 | normal? (regression, may need bisecting, clear steps to reproduce) | [#14196 Regression in 1.5 / PDF export: Images outside the media box are needlessly exported](https://gitlab.com/inkscape/inbox/-/work_items/14196) | labelled regression, has steps to reproduce, active in the last 2 weeks, 2 comments |
| 53 | normal? (clear steps to reproduce) | [#14217 Empty-looking dialog when Export asks to overwrite a file containing ‘&’](https://gitlab.com/inkscape/inbox/-/work_items/14217) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#14216 Legacy (cairo) PDF export skips transforms with a small scale (v1.5 alpha)](https://gitlab.com/inkscape/inbox/-/work_items/14216) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | easy? (described as a small change, clear steps to reproduce) | [#14211 --export-latex and --export-text-to-path persist into later command-line exports (v1.5 alpha)](https://gitlab.com/inkscape/inbox/-/work_items/14211) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 3 comments |
| 53 | normal? (clear steps to reproduce) | [#14210 PDF export ignores an empty clipPath (v1.5 alpha)](https://gitlab.com/inkscape/inbox/-/work_items/14210) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#14209 PDF export ignores a clipPath whose content is inside a group (v1.5 alpha)](https://gitlab.com/inkscape/inbox/-/work_items/14209) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#14207 PDF export uses the first face of a .ttc font collection (v1.5 alpha)](https://gitlab.com/inkscape/inbox/-/work_items/14207) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 0 comments |
| 53 | normal? (clear steps to reproduce) | [#14205 Opening multiple SVGs in Windows through Explorer no longer opens in new tabs (v1.5 alpha)](https://gitlab.com/inkscape/inbox/-/work_items/14205) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 3 comments |
| 53 | normal? (regression, may need bisecting, clear steps to reproduce) | [#14173 Regression: Small (or colormapped?) embedded images not shown in PDF in 1.5](https://gitlab.com/inkscape/inbox/-/work_items/14173) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 2 comments |

Hidden: 11 are not bug reports, 1 is closed off by labels.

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

Hidden: 15 are not bug reports, 4 have an open PR.

Note: comments were not read (this GitLab shows them only with a token), so claims may be missed.

## Codeberg/pages-server (codeberg.org)

**AI policy: no ai policy found.** Nothing about AI was found in the contribution docs. Read them anyway.

| Score | Difficulty | Issue | Why |
|---|---|---|---|
| 53 | normal? (clear steps to reproduce) | [#559 Conditional requests are ignored: If-None-Match and If-Modified-Since always return 200 with the full body](https://codeberg.org/Codeberg/pages-server/issues/559) | filed with a bug template, has steps to reproduce, active in the last 2 weeks, 1 comment |
| 51 | normal? (a single bug with no special signs) | [#272 HSTS preventing branch.repo.user.domain.tld subdomains from being accessed without custom domain](https://codeberg.org/Codeberg/pages-server/issues/272) | labelled bug, active in the last 2 months, 3 comments |
| 45 | normal? (open for 3 years) | [#203 MIME types work not as expected](https://codeberg.org/Codeberg/pages-server/issues/203) | labelled bug, 0 comments |
| 43 | normal? (clear steps to reproduce) | [#540 Underscores in URLs based on usernames](https://codeberg.org/Codeberg/pages-server/issues/540) | filed with a bug template, has steps to reproduce, 0 comments |
| 40 | normal? (a single bug with no special signs) | [#298 Do not redirect when appending .html to path](https://codeberg.org/Codeberg/pages-server/issues/298) | labelled bug |
| 35 | normal? (a single bug with no special signs) | [#386 Fix sequence of branches](https://codeberg.org/Codeberg/pages-server/issues/386) | labelled bug, quiet for over a year, 1 comment |
| 28 | easy? (small text, docs or message change, clear steps to reproduce) | [#509 Pages Documentation Wrong](https://codeberg.org/Codeberg/pages-server/issues/509) | title describes a bug, has steps to reproduce, quiet for over a year, 0 comments |
| 25 | normal? (a single bug with no special signs) | [#495 Setting `ACME_API` to `https://acme.mock.directory` is failing.](https://codeberg.org/Codeberg/pages-server/issues/495) | title describes a bug |
| 25 | normal? (protocol or networking internals) | [#477 [Project-Site/APEX-Domain] SSL connection to custom subdomain (www) fails](https://codeberg.org/Codeberg/pages-server/issues/477) | title describes a bug |
| 25 | normal? (a single bug with no special signs) | [#476 Rewriting doesn't work (as expected?)](https://codeberg.org/Codeberg/pages-server/issues/476) | filed with a bug template, quiet for over a year, 0 comments |

Hidden: 25 are not bug reports, 1 is locked.
