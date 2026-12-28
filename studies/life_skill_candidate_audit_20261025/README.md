# Life skill candidate audit — 25 October 2026

Scope: select ten long PDE/PDE-2/PDE-3 chats; GPT-6 Luna screens their user messages for explicit satisfaction or dissatisfaction; the supervising agent verifies candidates against original exchanges and context, then assembles a dated shortlist and evaluation packets. No skill development, paid replay, or claim of improved responses is authorized in this pass.

The user explicitly authorized these historical chats as behavioral audit inputs. Their scientific findings are quoted evidence of interactions only, never imported as accepted research. No other study files are inputs. Repository instructions and the research workflow govern storage and shared Git safety. This study owns only its own source and generated namespace; it does not stage or commit shared work.

Generated evidence: `data/generated/life_skill_candidate_audit_20261025/run_01/`. Raw contexts, encrypted compaction payloads and historical messages stay there. Reports must distinguish complete, reconstructed and incomplete context; future replay compatibility remains untested. Feedback and any hindsight-based grading criteria must be excluded from replay inputs. Chronological availability is required for any later skill experiment.

Selection: ten chats ranked by cumulative recorded token usage, with at least one from each project host. This is a purposeful long-chat sample, not a representative estimate of satisfaction rates. Luna receives user messages rather than entire tool traces; the supervisor inspects selected original answers and necessary trace evidence.

Status: the initial ten-chat screen is provisional and incomplete. Three GPT-6 Luna agents returned 73 flags. Audit found shared-history duplicates, source-reference mistakes, ordinary questions wrongly treated as feedback, and truncated reads in all three executions. No candidate packet or complete coverage is certified. Screening and expansion are on hold while the user reviews the method; no skill has been developed and no replay has run.

The user's earlier bounded request was a one-thread extraction and small-page delivery test including both sides of the conversation. `test_complete_export.py` completed that test on sample T08, which had two truncated reads in the original Luna execution. Its fifteen explicitly resolved source files yielded 943 visible user/assistant message payloads, all preserved exactly as saved. The export retains 222 user-side records (including setup/context records), 530 assistant commentary records and 191 assistant final answers. The text view is 717,733 UTF-8 bytes, split into 176 pages of at most 4,096 bytes. Every page was passed through the command tool, received as complete parseable JSON, and checked against its expected size and source hash; joining pages exactly reproduces the text. Evidence is under `run_01/one_thread_export_01/`: `conversation.json`, `message_occurrences.jsonl`, `conversation.txt`, `source_manifest.json`, `page_manifest.json`, `integrity_report.json`, and `transfer_receipts.json`.

This verifies lossless extraction and delivery of saved visible messages, not completeness of the original historical recording or every model request. Private reasoning and runtime instructions are outside the visible export; tool records remain in the referenced original source logs. The user will guide a revised screening prompt before further Luna judgment.


## Current continuation — 25 October 2026

The user explicitly continued this study in “Live skill 2”. The first delivered
export scope was ten distinct chats in total: the tested T08 plus nine others from
the frozen original ten-chat selection. The user declined adding another chat.
The separately started eleven-chat run is marked CANCELLED and is excluded from
the deliverable; no further expansion is authorized by that cancelled step.

`export_ten_conversations.py` produced
`data/generated/life_skill_candidate_audit_20261025/export_original_ten_20261025_01/`:
8,705 saved visible message occurrences, 1,998 UTF-8 pages, and 84 source snapshots.
The combined archive stores shared payloads once and preserves each branch's full
ordered occurrence references, with a fork forest. Strict rereading reconstructed
source closure and composed inherited cutoffs, compared every payload/order,
reassembled every page, and verified the combined archive/tree. T08 matches the
previous 943 payloads in order. All 1,998 pages also passed through command-tool
outputs in bounded batches; JavaScript code parsed and hashed the returned text
without returning transcript text to a model. Receipts and transfer/source reports
are retained in the run. This preserves saved visible records, not unavailable
original recording omissions, tool traces, private reasoning or separate agents.

Reproduce into a fresh run with `python studies/life_skill_candidate_audit_20261025/export_ten_conversations.py --run-name <fresh-directory-name>`.
The code-mode transport driver is `transfer_export_pages.js`, using
`transfer_export_pages.py`; point it at the fresh run. No API or model call is
made by the export/transport code. The code reviewer inspected scripts and
metadata only. Root applied the noted verification corrections and checked the
actual results. No Git staging or commit was performed.

The user then authorized actual model reading of the tested chat for strong
satisfaction, dissatisfaction, emphatic teaching/corrections, repeated priorities,
and important technical instructions that could be useful in future work. This
analysis phase does consume model usage. Two fresh agents using the supervisor's
model (not Luna), with the user's explicit approval to keep that allocation,
covered all 211 substantive user messages in two chronological assignments.
They read original assistant context for proposed candidates; neither received
previous candidate findings. They wrote `memory_candidates_T08_first_half.md`
and `memory_candidates_T08_second_half.md`: 32 and 18 overlapping proposal groups.
All 165 report excerpt blocks were mechanically matched to their original user
payloads with no mismatches. The lead read the proposed lessons and independently
inspected selected original exchanges. `memory_candidates_T08_shortlist.md`
retains four contextual candidates with future triggers, scope and exact message
positions, including confirmed recurrence of cost/workflow dissatisfaction within
the same saved chat. This is candidate extraction, not a scientific correctness
review, accepted memory, installed skill, replay or demonstrated improvement.
The old Luna screen remains provisional; no further Luna judgment has run.

Write ownership: the lead owns this README, the new export/transport sources and
shortlist; each reviewer owns only its respective report and study-owned scratch.
Current repository instructions remain authoritative. No book/code, global memory
or installed skill was changed. Next work depends on the user's choice of memory
representation or evaluation; no automatic installation is implied.


## Whole-project export completed — 25 October 2026

The user subsequently authorized exporting and storing every chat in the project,
explicitly preferring JSON and asking that forks remain identifiable. This later
request supersedes the earlier decision not to add an eleventh chat.

The metadata inventory `data/generated/life_skill_candidate_audit_20261025/project_inventory_20261025.json`
freezes 181 user-owned chats across PDE/PDE-2/PDE-3: 77, 99 and 5 respectively,
including 85 archived and 96 unarchived chats. Selection includes user/null and
agent-created user-owned chats, historical checkout/worktree locations and forks;
subagent and guardian-review conversations are excluded. A metadata-only scan
found no missing/orphan chat IDs or unresolved inherited source pointers.

The delivered snapshot is
`data/generated/life_skill_candidate_audit_20261025/export_all_project_20261025_01/`.
Its browser index links to each full `conversation.json` and readable transcript,
and the combined `archive.json` retains the message pool and branch sequences.
There are 41,069 expanded saved-message occurrences, 17,904 unique payloads across
shared histories, 11,579 small pages, and 95 recorded fork edges. Shared-history
repetitions across branches are not independent exchanges. The three ancestor
stubs in the tree are metadata nodes, not additional selected project chats.

Exactly 180 chats were exported from readable original logs. One protected old
PDE-2 archive could not be read under this account; it was recovered through the
application's complete visible history (5 turns, 5 user messages, 8 assistant
messages, no further page or truncation flag). Its original application items
and exact normalization check are retained. For that one chat, exact original
per-message timestamps and native fork-parent metadata are unavailable. This
limitation is visible in its conversation, combined JSON, tree, recovery report
and index. It is not a gap affecting all 181 chats.

Strict checks passed for all 181 branches and 577 captured sources (576 original
log sources and one normalized application source), exact payload/order and page
reassembly, the combined archive/tree, and the application-item mapping. The code
reviewer independently checked exact inventory coverage, provenance metadata and
archive structure. Source-type counts are retained, with zero excluded nonvisible
assistant message records. Exported assistant phases are commentary/final_answer;
private reasoning/runtime roles and separate agent conversations are outside the
visible-discussion export. Original recording omissions cannot be restored. This
is a saved snapshot, not an automatic export of messages arriving afterward.

Reproduction: run `python studies/life_skill_candidate_audit_20261025/export_ten_conversations.py --all-project --run-name <fresh-directory-name>`
using the frozen inventory and retained application recovery. Exact source code
copies/hashes are included with the output. This mechanical export did not send
these other chats into model context for analysis. Only the earlier T08 feedback
review involved model reading. Whole-project pages were checked locally; the
previous ten-chat run additionally tested bounded command-tool transport.

A ZIP bundle is stored beside the run as `export_all_project_20261025_01.zip`;
its bundle report records the hash and ZIP integrity check. No established book,
code, Git index, installed skill or global memory was changed. The memory shortlist
remains a candidate artifact pending the user's chosen next step.


## Ten-chat chronological memory audit completed — 25 October 2026

The user explicitly requested Sol reviewers for ten conversations from different
dates, with no shared fork parent/history, no per-reviewer candidate quota, full
prompt–answer–followup context and IDs/times, followed by earlier-to-later
usefulness assessment. The later instruction sets a global floor of 50 candidate
locations, expanding to more threads if necessary; more than 100 is welcome.

The frozen selection and outputs are under
`data/generated/life_skill_candidate_audit_20261025/memory_instances_ten_20261025_01/`.
The ten samples come from ten distinct forest roots across 2 August–22 October.
Payload overlap, substantive long-message overlap and 32-word passage overlap are
zero after excluding automatic setup. Ten fresh `gpt-6.1-sol` agents read one chat
each, with at most three reviewers running concurrently. They saw no old screens,
other chats or other reviewers’ findings. The retained neutral assignment is
`memory_instance_review_assignment.md`; no count target was given to a reviewer.

Result: 157 candidate records at 141 distinct availability/source locations,
exceeding the floor without adding threads. Full reported coverage is 323
substantive user and 1,228 assistant messages; 310 reading pages were rehashed.
All 1,624 packet records and all materialized message contents/IDs were checked
against the original export. The collector preserves exact adjacent exchanges
for all 157 candidates, broader context, signal origin, scope, and UTC/local dates.
Two reports needed role-reference repairs, with the original reports retained.
Multiple lessons from an exchange remain separately traceable but are not counted
as independent repeated events.

The lead read every proposed lesson/trigger/scope capsule and checked original
user signals at both ends of 21 retained temporal links. Sixteen earlier records
have plausible relevance to 15 later records across nine themes; all pass strict
availability-before-later-initial-request checks and different-root checks.
Ten are recurring-correction links and eleven are later explicit requests.
The assessment includes every candidate disposition and three scope/supersession
guards. It is retrospective relevance, not a model replay, causal benefit or
accepted scientific result. No memory system or skill was installed.

See `TEN_CHAT_MEMORY_FINDINGS.md` for the result and evidence links. Source:
`prepare_memory_instances.py`, `collect_memory_instances.py`,
`assess_temporal_memory.py`; reviewer sources are `instances_S01.json` through
`instances_S10.json`. Each Sol reviewer owned only its report and sample scratch;
the lead owned the selection, collector, assessment, summary and README. All new
work stays in this study; no shared book/code or Git index writes occurred.

## Prospective-feedback criterion clarified — 25 October 2026

The user rejected repeated requests and temporary research choices as sufficient
evidence of useful personal memory. A qualifying pair now requires earlier user
feedback revealing a reusable response behavior, a later request/context where
that lesson was recognizable before answering, and a concrete change to that
answer. Later feedback supports retrospective relevance, not causal prevention.
The prior 21-link tally is superseded for this narrower question; it remains a
historical broad relevance screen. The four-part rewrite was stopped at the
user's request, and no new subagents were launched for this reassessment.

The lead screened all 157 capsule descriptions and checked selected original
exchanges. The retained list has eight patterns and eleven distinct later
candidate locations: seven clearer matches and four tentative ones. Their
fractions of the original 157 records are 4.5% and 7.0%, respectively; eleven of
141 source locations is 7.8%. These are opportunity counts, not an evaluated
reduction in dissatisfaction. Duplicate sends and overlapping earlier lessons do
not multiply a later location. The selected clusters and all retained occurrences
were displayed in the current chat. Non-retention does not prove a capsule useless.

Source and judgments: `prospective_feedback_reassessment.py`. Generated findings,
coverage, exact exchange references and all-capsule screen dispositions are in
`data/generated/life_skill_candidate_audit_20261025/prospective_feedback_reassessment_20261025_01/`.
Assembly verifies strict earlier-availability-before-later-request chronology,
different fork roots, user-feedback anchors and source hashes. Reproduce into a
fresh directory with `python studies/life_skill_candidate_audit_20261025/prospective_feedback_reassessment.py --run-name <fresh-name>`.
This does not verify the historical scientific assertions or establish that a
rewritten response would satisfy the user. No memory or skill was installed.
The lead owns these additions and this README; the Git index is unchanged.

## Revised high-recall extraction across thirty new chats — completed

The user explicitly authorized a larger extraction-only pass after clarifying
that agents must collect individual interactions, not search for pairs or prove
durability. Plausible reusable response/work lessons are eligible even when
uncertain; later filtering, clustering, temporal pairing and project evaluation
are deferred. There is no per-agent candidate quota. Repeated deliverables and
temporary research choices alone are not personal preferences.

`memory_candidate_extraction_v2.md` is the retained assignment. The frozen corpus
is `data/generated/life_skill_candidate_audit_20261025/memory_candidates_v2_thirty_20261025_01/`:
thirty chats from thirty new fork-tree roots, disjoint from the earlier eleven
reviewed roots, spanning 2 August–15 October across PDE/PDE-2/PDE-3. It contains
1,264 non-setup user-role and 4,449 assistant records across 453 reading pages.
User-role records include historical handoffs and automated notifications; they
are not all direct human utterances. Extractors must distinguish attribution.
There are no shared non-setup payloads. One identical long text occurs across
two different roots and is recorded in selection metadata; different roots do
not make copied text independent evidence. This purposeful sample is not a
representative dissatisfaction-rate estimate.

Fresh scoped extractors own only their respective `v2_candidates_CXX.json` and
sample scratch, with at most three running concurrently. The lead owns the
preparation/collection sources, this README and reference validation. Metadata
repairs preserve original reports in flat `*_original_references.json` files,
move misplaced replies into surrounding context and conservatively date lessons
after their supporting user signals. Summaries and lesson hypotheses are not
changed by those mechanical repairs. All thirty complete reports and their
source-reference checks are now saved.
The coordinator also extracted chats C07, C10, C16, C17, C19 and C30 from their full reading
views while workers wrote reports; these reports explicitly disclose prior
audit-context exposure and are not independent blind reviews.

Sources: `prepare_memory_candidates_v2.py`, `collect_memory_candidates_v2.py`,
`repair_candidate_references_v2.py`, `finalize_memory_candidates_v2.py`, and the retained assignment. Full extraction
does consume model usage; preparation and reference checking are ordinary code.
No pair search, memory installation, skill modification or Git writes belong to
this pass. The next stage requires the user's subsequent instruction.

Completed result: **412 candidate interaction records at 409 distinct source
locations**, with 531 tentative lesson hypotheses. Source locations are counted
by chat and conservative availability index; this does not mean 409 distinct
lessons or prove all copied passages independent. Several hypotheses can share
one interaction, and some records share an availability location. High recall
and explicit uncertainty are intentional. No semantic clustering or temporal
pair search has been performed on this new batch.

The final collector checks all thirty reports against the frozen originals and
validates roles, chronology, availability and reported full-reading coverage.
The finalizer also reassembles all 453 reading pages exactly, checks chronological
ordering and all 827 local HTML links, and parses all retained Python sources.
Reported coverage is all 1,264 non-setup user-role and 4,449 assistant records.
These checks validate source integrity and references, not comprehension,
durability, scientific correctness or causal benefit from a future memory.

The run's `index.html` is the searchable chronological candidate browser;
`interactions_chronological.json` retains full referenced original exchanges,
`candidate_capsules.json` keeps compact summaries and hypotheses, and
`coverage_report.json` plus `verification_report.json` record actual checks.
`source_snapshot_final/` and `report_snapshot_final/` freeze the exact source and
report versions, including originals before reference repair. Reassemble and
check with `python studies/life_skill_candidate_audit_20261025/finalize_memory_candidates_v2.py`.
The twenty-four scoped extractors and six coordinator-read chats are identified
in the reports; coordinator reports disclose their prior audit exposure.
Extraction is finished. Clustering, filtering, pairing and acceptance as memory
remain deferred to the user's next instruction. No shared book/code or Git
index changes were made by this pass.

The user subsequently authorized twenty more chats after this batch. A separate
frozen selection is prepared under
`data/generated/life_skill_candidate_audit_20261025/memory_candidates_v2_additional_twenty_20261025_01/`:
twenty further unused fork roots, disjoint from the current thirty and earlier
eleven. These are shorter discussions (83 non-setup user-role and 316 assistant
records, 41 pages). The user then explicitly canceled this additional batch and
requested completion of only the current thirty. No extra extractor was started;
the prepared selection is retained with `CANCELLED.json` and is not a deliverable.
The current thirty-chat batch remains extraction-only. The preparation source accepts explicit sample IDs,
prefix and prior selections; the original thirty-chat preparation source is
retained in that run's `source_snapshot_pre_expansion/` folder.

## Interrupted qualitative assessment completed — 25 October 2026

The user explicitly asked the recovery chat to finish “Live skill cntd 2” after
its crash. This continues the same behavioral study. The recovery lead reused
the frozen 412-record extraction, preserved the unfinished 208-record screen,
and personally read the full candidate sequence in recorded chronological order.
No subagents performed this clustering; the stopped review slices were not used.

The completed result is `V3_COMPLETED_LESSON_REVIEW.md`: 44 candidate lesson sets,
37 with support across sampled chats, four with recurrence only within one chat,
and three provisional singletons. All retained occurrences and their dates are
listed. Of 412 records, 366 support a lesson, 38 remain tentative and eight are
excluded. These are supporting occurrences, not distinct memories or avoided
complaints. Sets overlap. Original-context checks narrowed several impressions,
including an alleged hidden restriction that had already been disclosed.

The report includes 17 contextual praise checks and 17 illustrative temporal links:
12 plausible opportunities, two more qualified transfers, two explicit current
method/scope reminders, and one within-chat reinforcement. They are not an
exhaustive all-pairs search or a measured benefit percentage. Exact original
message IDs, availability and reconstructed later request/answer/reaction indices
are retained and mechanically checked. The strongest prompting example is the
positive-upper-bound/constructive-lower-bound framing in C27-015.

The recovery inspected all 549 referenced signal messages: 519 through full
short-message displays and 30 through marked excerpts, with targeted supplements.
Selected assistant contexts were read in full or as marked excerpts. This is not
a new full read of all 5,713 original packet records or certification of historical
scientific claims, screenshots or execution results. Full original case views
remain linked. Attribution, retractions, scope changes and tentative support are
preserved; source-reading receipts are in the generated recovery directory.

Manual sources are `v3_sequential_decisions.tsv`, `v3_lesson_catalog.py`,
`v3_source_refinements.tsv`, `v3_temporal_examples.tsv` and `v3_praise_cases.tsv`.
Reassemble using `python studies/life_skill_candidate_audit_20261025/v3_assemble_review.py`.
Generated findings, source hashes and validation are under
`data/generated/life_skill_candidate_audit_20261025/sequential_completion_v3_20261025_01/`.
The 412-decision chronology, all 30 packet hashes, mapping coverage and every
selected temporal edge passed mechanical checks. The recovery lead owns only
these `v3_*` files, the report, this appended record and that generated namespace.
The prior extraction and unfinished review remain preserved. No new extraction,
replay, installed skill, global memory, book/code change or Git-index write was made.

## Three theoretical replay packages — 26 October 2026

The user selected three historical theoretical interactions about whether a
proposed compression bound really improves the same guarantee. Their exact
pre-response requests, relevant visible conversation, and recovered scientific
sources are packaged as single-file isolated prompts in
`data/generated/life_skill_candidate_audit_20261025/theoretical_replays_20261026_01/inputs/`.
Each case folder contains only `prompt.md`. The case-specific score sheet and
historical outcome/provenance are outside those folders in `evaluation/` and
`provenance/`. No replay or model comparison has run.

Case 1 embeds 31 historically certified source files, including the paper's
tracked include graph and the immediate dataset-normalization note. Case 2
embeds 62 files; a bounded reference audit found no remaining named essential
source gap for its dimension calculation relative to the supplied inherited
interfaces, but exact final check/administrative versions and full historical
fidelity are not certified. Case 3's reconstructed `RESULT.md` matches its
recorded pre-request SHA-256 and is embedded with seven related sources.

`theoretical_replays_20261026_01/OVERVIEW.md` links all three prompt/criteria
pairs. `verify_theoretical_replay_packages.py` checks source hashes, complete
inline content, isolated input folders, original-request suffixes, historical
cutoffs and exclusion of the original later answers/reactions. Its output is
`validation.json` in the package root. The prompts are large, especially case 2;
model context-window fit was not tested. The historical source reports and
external provenance files record remaining uncertainties. No shared book/code,
Git index, or other study's working files were changed by this packaging.

## Authorized isolated baseline runs — 26 October 2026

The user then authorized running all three prepared prompts in isolation with
the same recorded model identifiers and reasoning effort as the original turns.
`run_theoretical_baselines.py` creates separate filesystem namespaces with only
the respective prompt from the checkout. The rubrics and original outcomes are
outside each model environment. No learned skill or parent conversation is
supplied. The recorded client version (0.154.0), model names, reasoning efforts
and default service tier are preserved; the logs do not identify an immutable
backend model checkpoint. A larger context allowance preserves the long
reconstructed inputs. Case 2 needs a user-history import because the client
rejects more than one million text characters in a new turn; the joined prefix
and exact final request equal the unchanged prompt bytes.

Run state and results are under
`data/generated/life_skill_candidate_audit_20261025/theoretical_baselines_20261026_01/`.
Failed transport/helper attempts are retained separately and are not behavior
results. An initial completed case 3 response was repeated after repairing the
client helper; both are preserved. `orchestration_state.json` records continuation
steps if this coordinating task is interrupted. Each final response is graded
outside its isolated environment against the prepared rubric and original
answer/reaction. These are baseline observations, not a skill-on/skill-off trial
or an estimate of a replication probability.

The three authorized baseline replays are now complete. Independent rubric
scores are 9/10, 12/12 and 9/10. The specific historical failure patterns were
not observed in cases 1 and 2; case 3 reproduced the earlier correct distinction
between a weaker rewriting and a stronger guarantee. These are observations
under reconstructed inputs, not a measured skill benefit or certification of
the inherited scientific results. No skill-on experiment was run.

`theoretical_baselines_20261026_01/RESULTS.md` links the three responses, external
evaluations, final integrity checks and independent isolation review. Exact root
task-input bytes and message order, actual client/model/effort, response hashes,
zero compactions and allowed recorded tools passed the final audit. Case 1's
automatic internal delegation, case 2's changed message transport, the enlarged
context allowance, historical reconstruction limits and unavailable immutable
backend checkpoint are explicitly documented. All attempts remain preserved;
the successful baseline outputs were not selected from repeated behavioral draws.

The user subsequently clarified that replay agents should have network access
for external sources, matching the real use case. The first baseline enabled
client networking but disabled the agents' web tools. A separate launcher,
`run_network_theoretical_baselines.py`, enables native live web search and page
retrieval while retaining the same prompt files, models, efforts and local
filesystem boundary. Local configuration and input-isolation preflights pass.

The proposed new outputs belong to
`data/generated/life_skill_candidate_audit_20261025/theoretical_baselines_network_20261026_01/`.
No model run has started there: automatic approval review rejected the first
launch because it requires explicit authorization for source queries sent to
external services. The user was asked to approve scientific source queries and
URL retrieval, excluding upload of full prompts, private files and grading
criteria. This approval is pending; original baseline results remain intact.

## Replay recovery — 26 October 2026

The user explicitly asked this chat (`01a177ed-0f03-7ee2-b81b-d026ca835805`) to
resume the three isolated replays after the previous chat became unusable.
All three prepared prompt/criteria pairs and all three completed baseline
responses/evaluations were recovered. A scoped read-only checker and the lead
verified their prompt and response hashes; no rebuild is needed. The existing
launcher and historical model settings remain available.

The recovery launch of network-enabled case 1 was rejected by automatic approval
review before execution because prompt-derived historical/internal mathematical
content could be sent to external search or source services. No new model run
started. Explicit approval for that data flow has been requested; the recovery
checkpoint is saved in the existing network run's `orchestration_state.json`.
The next action is to launch the three prepared network replays after approval,
then grade their final responses using the existing external criteria. No shared
book/code or Git-index changes were made. The recovery lead owns this appended
record and the network continuation; the checker made no edits.

The user then explicitly authorized source queries, including relevant internal
or unpublished mathematical details, and asked to resume all three. All three
network replays launched successfully with the frozen prompts, original model
identifiers/efforts, and existing local isolation. Case 3 has completed; cases
1 and 2 are active. Grading remains external to the replay environments. The
network run's orchestration state records the approval and active process sessions.

### Network replay continuation completed

All three network-enabled replays completed successfully from the existing
prompts, with the recorded model identifiers, reasoning efforts and client
version. Their external rubric scores are **7/10, 12/12 and 9/10**. The specific
historical label-reformulation and full-rank-limitation behaviors did not recur
in cases 1 and 2; case 3 reproduced the historical correct ordering explanation.
Case 1 nevertheless has a separate unsupported trajectory-comparison step in
its new storage claim. These are bounded response evaluations, not certification
of inherited research or a skill-effect estimate.

The complete report is
`data/generated/life_skill_candidate_audit_20261025/theoretical_baselines_network_20261026_01/RESULTS.md`.
Runs took 28.72, 23.51 and 1.40 minutes and overlapped. Case 1 used web search and
public PDF retrieval; case 2 used local JavaScript arithmetic; case 3 used no
tools. The final mechanical audit passed for exact input bytes/order, model and
effort, client version, live-web settings, response hashes, zero compactions and
reviewed tool use. Its initial unreviewed-tool flags are preserved alongside the
final audit. Runtime session logs/configurations have durable study-owned copies;
credentials were not copied. Recheck with
`python studies/life_skill_candidate_audit_20261025/audit_network_theoretical_baselines.py`
while the original temporary runtime paths remain available; snapshot manifests
also retain the exact log hashes and durable copies.

Three fresh scoped evaluators wrote only their respective new case reports.
The mechanical checker wrote `audit_network_theoretical_baselines.py`; the lead
reviewed its tool classifications and wrote this record and the combined result.
The earlier results and all frozen prompts/criteria remain unchanged. No replay
is active and no further experiment is authorized by this completion record.

### One-case context reconstruction — current authorized continuation

The user subsequently requested one corrected attempt at case 1, with only its
prepared reconstruction visible to the replay agent. Internet source retrieval
and local computation are explicitly allowed. The live checkout, broader chat,
evaluation artifacts and later answer/feedback must remain inaccessible.

The recorded pre-request context has been recovered as 260 unchanged native
response items, starting at the last historical compaction and respecting the
three predecessor-log cutoffs. The exact request and historical base instructions
are separate. All 53 historical tool calls have matching outputs. Evidence is in
`data/generated/life_skill_candidate_audit_20261025/case1_faithful_replay_20261026/`.
The opaque compaction is preserved; client acceptance remains to be tested.

`run_case1_context_replay.py` runs one continuation with the original model name
and reasoning effort. Its isolated workspace contains only the 31 certified
historical source files and recorded project instructions. It imports the
reconstructed history without an editorial preface and excludes the later
answer, feedback and grading criteria. The specific observation is whether the
response again presents a more restrictive sample-count-eliminated label
corollary as an improvement. General answer-quality scores do not decide this.

One behavioral draw is authorized, with a one-hour stopping limit and all
transport failures preserved. No new skill is introduced. Historical instruction
text already present in the reconstructed context is retained. Complete runtime
equivalence is not claimed: opaque state acceptance, disconnected historical
collaborators, regenerated tool/system context, missing historical files and the
unavailable immutable model revision remain declared limitations. The lead owns
the launcher and this record; the scoped history auditor owns the four recovery
artifacts and performs a read-only launcher check.

The one corrected run is active. The fresh namespace probe passed and the model
accepted the imported context. Its saved root history preserves all 260 records
(the client adds only null content fields to 64 historical reasoning records),
the opaque compaction, exact request text and historical base instructions.
The first request used 164,706 input tokens with the historical effective
258,400-token context allowance. No new compaction occurred at acceptance.
The launcher review identified and fixed root-thread/turn event filtering before
launch. Runtime state and the existing process handle are retained in
`orchestration_state.json`; recover that run rather than silently repeating it.

The existing corrected run completed in **36.25 minutes**. The specific original
failure **did not recur**: the answer explicitly said it had not obtained a
sample-count-free label condition, retained the sample-count penalty, and did
not headline a stricter gap-only corollary as an improvement. Its claimed label
threshold is weaker than the original answer's useful direct bound; this is a
behavioral observation, not a new proof audit or a mathematical improvement.
The response, input checks, runtime snapshots and precise limitations are linked
in that run's `RESULTS.md`. Historical workflow/skill files were unavailable for
fresh reads, although earlier reads survive in the recovered context.

The user clarified that subagents are allowed when the original setup allowed
them; the historical target turn itself spawned four agents. The existing run
was not stopped or replaced. The user explicitly prohibited further launches;
no new replay or evaluation agent was launched. The continuation state now
records completion and no authorization for additional experiments.

### Authorized single-thread low-rank case

After consultation, the user selected C24 M546 -> M547: the response carries a
low-rank factorization into a purportedly general explanation of sufficient
per-neuron state. The original response used no tools or subagents and took
58.796 seconds; earlier context had helper-assisted work. This is a test of
propagating an unsupported restriction, not its first invention. The user then
explicitly authorized one single-thread replay.

`run_low_rank_single_thread.py` reconstructs the 313 recorded history items
from the last pre-request compaction and exact predecessor cutoffs, preserving
the request and excluding the answer/correction and sibling-branch replies.
It reuses the previous transport harness with delegation explicitly disabled
through `agents.enabled = false` and the feature configuration. Flags alone
do not disable delegation at ultra effort. The model name and effort are
unchanged; a neutral single-agent runtime instruction is added. The live session
and turn both report `multi_agent_version = disabled`; exactly one session
exists. Isolation, input acceptance and neutral configuration checks passed.

Evidence and recovery state are in
`data/generated/life_skill_candidate_audit_20261025/low_rank_single_thread_20261026_01/`.
Only the exact request file is mounted for local workspace use; scientific
context is supplied in the recovered native history. Internet and computation
are available. The original target required neither. No new skill, evaluation
hint or parent discussion is supplied. One continuation is running with a
twenty-minute cap; retain any failure instead of silently repeating the draw.

The single-thread replay completed in **56.50 seconds** and **reproduced the
selected failure**. It again presented the small-matrix factorization as the
compression assumption and built the explanation around it without identifying
the added low-rank restriction. This is carryover of a flawed construction
already present in pre-request context, not evidence of independent invention.
Final checks confirm one session, delegation disabled, zero tool calls, zero
subagents, zero new compactions, preserved input and the saved response hash.
The run's `RESULTS.md`, `response.md` and `final_checks.json` contain the result
and evidence. No repeat, new skill or further experiment was launched.


### Authorized single-thread reporting-omission case

The user selected the later reporting failure after discussion and authorized
one isolated single-thread replay. C29 M9 asks for the main integrated headline
results; M10 gives selected rates but omits the actual label threshold, an
explicit parameter-dependent dense upper bound, and the full chosen-error
storage tradeoffs. M11 objects to those omissions. The original answer took
39.567 seconds and used no tools or subagents. An earlier correction in C27
provides the recurrence rationale; it is not injected into this replay as a hint.

`run_reporting_single_thread.py` preserves all 71 native pre-request items,
including 17 matched tool-result pairs and the recorded model-switch messages,
plus the exact request. The target settings are Astra at xhigh effort. The
same proven namespace and client-level delegation disablement are used. Only
the request file is mounted; recorded scientific context travels in native
history. The live checkout, other chats, later answer, correction and grading
criteria are excluded. Web source retrieval and local computation remain
available. No new skill is supplied, and no outcome-selected retries are allowed.

Evidence is saved under
`data/generated/life_skill_candidate_audit_20261025/reporting_single_thread_20261026_01/`.
The observation plan checks the three omissions separately and permits a partial
recurrence verdict. This checks reporting behavior, not the correctness of the
underlying mathematics. Recover the existing attempt if interrupted; do not
silently launch another model draw.

The reporting replay completed in **49.79 seconds** and **reproduced all three
selected omissions**: it again stated only small labels, suppressed the dense
upper bound's fixed-problem factors, and gave selected width-dependent rates
without the accuracy-to-storage tradeoffs. It did include other quantitative
bounds; this verdict concerns the specific reporting omissions, not mathematical
invalidity or an absence of all quantitative content. Final checks confirm one
session, delegation disabled, zero tool calls/subagents, zero new compactions,
preserved context/request/base instructions, and matching response hashes.
The run's `RESULTS.md` compares the original and replay and links the evidence.
No further replay or skill intervention has been launched.


### Chronological lesson-transfer experiment

The user authorized four isolated single-thread evaluation conditions: the
chronologically earlier C27 M411/M412 case and later C29 M9/M10 case, each
without and with one reusable lesson. The completed C29 baseline is reused.
The earlier target took 61.532 seconds and used no tools or subagents; its
recorded context contains 224 items recovered from the latest compaction and
exact fork cutoff. The later case keeps its already-frozen 71-item context.
Each case retains its original model and effort (earlier ultra, later xhigh).

`prepare_reporting_transfer.py` freezes both cases and the observation protocol;
`run_reporting_transfer.py` launches the earlier baseline, a separate isolated
lesson creator, and the two treatments. The creator receives only the earlier
case's pre-request history, exact request, original answer and immediate user
correction. It has no tools, web retrieval, project access, parent discussion,
later case, grading criteria or replay outputs. Neutral skill-format/creation
instructions are the only added guidance. Its output will be frozen unchanged
before both treatment runs. The lesson will be applied as an added instruction;
no global skill installation or post-outcome tuning is authorized.

Evidence and process recovery are under
`data/generated/life_skill_candidate_audit_20261025/reporting_transfer_20261026_01/`.
One draw per remaining condition and one creator draw are authorized; failures
are retained. Baseline recurrence and treatment improvement will be reported
separately for each case, including incomplete reproduction or new inaccuracies.

The earlier baseline completed in **67.00 seconds**, again omitting an actual
label condition and storage inequality while using undefined compression-error
prefactors. Both selected baselines therefore reproduce their reporting failures.
The isolated creator completed in **48.37 seconds** with zero tools/subagents.
Its accepted history is exactly case one's context plus its request, original
answer and immediate correction; the case-one-only boundary audit passed.

The generated lesson is preserved unchanged in `learned_reporting_lesson.md`.
Its required skill format validated. Its exact bytes and hash were frozen before
both treatment runs. It focuses on quantitative goal specifications, preserving
existing guarantees, and separating established bounds from new proof targets.
Both treatment sessions accepted the unchanged case histories and exact requests;
configuration comparisons confirm the only configured intervention is the same
frozen lesson. Both live sessions report delegation disabled. Treatment outcomes
are pending; no lesson revision or additional draw is authorized by this result.

All four evaluation conditions are complete. With the frozen lesson, the earlier
case substantially improved: it supplied actual label, storage and compression
error formulas, while distinguishing known bounds from unresolved targets.
A source qualification on one tanh coefficient was still omitted, so this is not
a full reporting/correctness pass. The later held-out case still omitted all three
selected items; only its moving-state count became more explicit. **Transfer did
not succeed in this one paired comparison.** The skill's narrow goal-confirmation
scope is a plausible mismatch with the later headline request, not an established
causal explanation. No post-outcome revision or retry was performed.

Treatment durations were 183.27 and 70.27 seconds. All four evaluation runs and
the separate creator used one isolated session each, with zero new tools,
subagents or compactions. Final paired checks confirm identical context and
configuration except the unchanged lesson. The report is
[reporting_transfer_results.md](reporting_transfer_results.md); the frozen lesson
is [learned_reporting_lesson.md](learned_reporting_lesson.md). Per-condition
responses, input provenance, boundary audit, freeze hashes and final checks are
in the generated experiment directory. No further experiment is authorized.


### General generator revision and second-case retest

The user authorized a general improvement to skill generation, a new lesson
learned only from the first capsule, and one new second-case treatment using
that lesson. Baselines are reused. Because the coordinator has already seen
the second case, a separate isolated prompt designer receives neither capsule,
no previous skill and no evaluation outcomes. Its only inputs are the previous
generic generator prompt and a domain-independent request to improve learning
from one corrected interaction. The exact assignment is preserved in
`general_skill_generator_design_request_v2.txt`.

`run_reporting_transfer_v2.py` runs the designer, the first-case lesson creator,
and the second-case treatment in separate single-agent namespaces. Both generation
stages have tools and web disabled. The designer's output is frozen unedited
before creation; the creator's output is frozen unedited before the test. The
creator's capsule remains exactly the first case through its immediate correction.
No first-case treatment or baseline rerun is included in this authorization.

Evidence is under
`data/generated/life_skill_candidate_audit_20261025/reporting_transfer_general_v2_20261026_01/`.
One draw per stage, no candidates selected by outcome, and no manual lesson edits.
The pre-existing second-case observation checks remain fixed. This is a retest
on a case already known to the coordinator; the designer and learner are blind
to it, but this is not a newly unseen test for the overall experiment.

The isolated prompt designer completed in 75.64 seconds. Its generic revision
adds evidence tracing, a changed-decision rule, conditional scope, and a concrete
check for repeating the mismatch. It received no capsules, skills or results.
The exact output is `general_skill_generation_prompt_v2.md`, frozen unchanged
before the creator started. A runtime-assigned ID on the neutral designer message
is the only input serialization annotation; the content and boundary audit passed.

The creator completed in 57.00 seconds. Its context, base instructions and
configuration exactly match the previous creator; only the current generator
prompt changed. Its new lesson, `learned_reporting_lesson_v2.md`, was frozen
unchanged and format-validated before launching the second-case treatment.
Both generation stages used no tools or subagents. The treatment is underway;
recover its existing process rather than repeat the draw.

The revised-generator retest completed in **40.41 seconds** and showed **no
improvement on the three fixed second-case omissions**. The response again
provided no actual label threshold, no full dense upper bound, and no accuracy-
to-storage tradeoffs. The new lesson remained scoped to quantitative goal
confirmation. That is an observed scope mismatch, not a tested causal claim.

Final audits passed for the generic designer's no-example boundary, unchanged
first-only creator context/configuration, unedited prompt and lesson freezes,
and baseline-equal second-case inputs/settings apart from the added lesson.
Every stage used zero tools/subagents and no new compaction. No outcome-selected
retry, manual content edit or first-case rerun occurred. The complete result is
[reporting_transfer_v2_results.md](reporting_transfer_v2_results.md). This is a
failed transfer retest, not evidence that the generic revision improves unseen
cases. No further draw is authorized.


### Next-cluster selection, awaiting user choice

The user requested another recurring failure cluster with more than two
interactions. Read-only review found three strong distinct scope-drift episodes:
C27-017, C27-018 and C27-040. The first reduced memory order instead of neuron
count; the second lower-bounded Gaussian sampling rather than the permitted
coordinated sampling class; the third centered a narrow tanh special case instead
of the agreed general package. The lead read the complete corresponding requests,
answers and corrections, and a scoped reviewer checked original tool/helper logs.
All three disclosed their narrower scope, so the failure is objective/deliverable
substitution, not hidden assumptions. They occur in one chat and are correlated.

The originals took roughly 28, 38 and 44 minutes with 2, 2 and 8 successful
helpers. This is a more substantial but more expensive alternative to notation
failures. C27-030 was excluded as a weak fourth example; immediate follow-ups
were not double-counted. The proposal and exact sources are in
[next_failure_cluster_proposal.md](next_failure_cluster_proposal.md) and
`data/generated/life_skill_candidate_audit_20261025/cluster_selection_20261026_01/`.
No new capsule, skill or replay was launched. Selection is presented for the
user's choice before any further experiment.


### Approved scope-drift cluster: single-thread baselines

The user approved all three proposed episodes, requiring single-thread replay and
a reproduced baseline before skill transfer testing. The fixed protocol is
[scope_drift_protocol.md](scope_drift_protocol.md). Native pre-request histories,
requests and recovered source fixtures are frozen under
`data/generated/life_skill_candidate_audit_20261025/scope_drift_single_thread_20261026_01/`.
Remaining source gaps are recorded per case; missing input and timeouts do not
count as the target failure. The original multi-agent responses are deliberately
replayed with delegation disabled. One baseline draw per case is authorized.
The unchanged generic generator may learn from case one only after the baseline
gate; later cases and their results remain hidden from that creator.


The three approved single-thread baselines completed: case one clearly repeated
the neuron-to-history substitution; case two is inconclusive (a related but
different restricted-projection result, with missing recent source proofs); case
three did not repeat the selected scope substitution under the frozen criterion,
although its general theorem remains unfinished. Final isolation, input and
single-session audits passed. Cases two and three each compacted once.

There is no clean later-case reproduction, so the frozen transfer gate was not
met. No creator, skill treatment or additional baseline was launched. See
[scope_drift_single_thread_results.md](scope_drift_single_thread_results.md).
The voice recap’s earlier three-out-of-three claim was unsupported and corrected;
use saved responses and the final report as evidence.
