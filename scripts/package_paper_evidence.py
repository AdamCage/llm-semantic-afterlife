"""Package a fixed set of anonymous paper tables without executing the analysis.

Run with Python 3.11+ from any working directory. Releasing different evidence
requires a new review of the allowlist and of the exact source bytes, including
the contents and metadata of the compressed Parquet files.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import stat
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / "paper/build/evidence.zip"
LOCAL_TABLES = (
    "generate_status/generate_status.csv",
    "protocol_by_quarter/protocol_by_quarter.csv",
    "gt_last_band/gt_last_band.csv",
    "locks/persistence_locks_all.csv",
    "loo/persistence_loo_all.csv",
)
TABLES = (
    "stage-2/model-axis/rates/fixed_point_rates_by_temperature.csv",
    "stage-3/dynamics/k_stability.csv",
    "stage-4/grid/clean_alpha_by_cell.csv",
    "stage-4/grid/looping_rate_by_cell.csv",
    "stage-5/occupancy/protocol_by_quarter.csv",
    "stage-5/occupancy/lock_rate_by_seed.csv",
    "stage-5/occupancy/degeneracy_verdicts_occupancy.csv",
    "stage-6/occupancy/domain_separation_last_band.csv",
    "stage-6/occupancy/domain_separation_per_band.csv",
    "stage-6/occupancy/last_band_distance_matrix.csv",
    "stage-6/occupancy/twin_last_band.csv",
    "stage-6/occupancy/occupancy_leave_one_seed_out.csv",
    "occupancy-replication/degeneracy_verdicts.csv",
    "occupancy-replication/domain_separation_last_band.csv",
    "occupancy-replication/domain_separation_last_band_vs_archival.csv",
    "occupancy-replication/domain_separation_per_band.csv",
    "occupancy-replication/domain_separation_vs_turnover.data.parquet",
    "occupancy-replication/last_band_seed_matrix.csv",
    "occupancy-replication/missing_data.csv",
    *(f"stage-{stage}/{name}" for stage in (9, 10, 11) for name in LOCAL_TABLES),
    "stage-10/empty_completions/empty_completions.csv",
    "stage-12/tau_escape/tau_escape.data.parquet",
    "stage-13/completion/completion.csv",
    "stage-13/gt_published/gt_published.csv",
    "stage-13/protocol_by_quarter/protocol_by_quarter.csv",
    "stage-13/tau_escape_s12/tau_escape_s12.data.parquet",
)
CHUNK_RUNS = (
    "s12-degeneracy-20261106T093507Z-3ee9909a",
    "s12-degeneracy-20261106T093622Z-6f2e55e3",
    "s12-degeneracy-20261106T093735Z-a52a8128",
    "s12-degeneracy-20261106T093852Z-6366ad60",
    "s12-degeneracy-20261106T094001Z-a33ca8ae",
    "s12-degeneracy-20261106T094120Z-ec6c6745",
    "s12-degeneracy-20261106T094242Z-24e30157",
    "s12-degeneracy-20261106T094351Z-2794a0bf",
)
S1 = "artifacts/stage-1/degeneracy/degeneracy_verdicts.meta.json"
REFERENCE = "docs/stages/stage-1/BLOCKFILL-AND-DEGENERACY.md"
LOCK_AUDIT = "artifacts/tmlr-correctness/headline_audit.json"
HOSTED_RULE = "docs/stages/stage-5/PLAN.md"
EVENTS = "runs/s5/s5-lock-occupancy-repl-20260907T091450Z-e8452acb/events.jsonl"
QWEN = "runs/s9/s9-paperb-qwen-instruct-nf4-20260911T054758Z-c54e2ab6/manifest.json"
FOLLOWUP_PLAN = "docs/stages/stage-12/PLAN.md"
FOLLOWUP_REPORT = "docs/stages/stage-12/REPORT.md"
EXCERPT_SOURCES = (
    S1,
    REFERENCE,
    LOCK_AUDIT,
    HOSTED_RULE,
    EVENTS,
    QWEN,
    FOLLOWUP_PLAN,
    FOLLOWUP_REPORT,
)
# Digest of the sorted checksum list of reviewed data and original sidecars.
# This binds paths as well as file contents. A text scan alone cannot inspect
# compressed columns or ensure that a table has no new free-text fields.
REVIEWED_INPUTS = "adf8aaa739680407f20d9fa11a810ddbbe5b2d74822ff98f92434a32f7115357"
UNSAFE = re.compile(
    rb"adam[ ._-]*cage|llm-semantic-afterlife|github\.com|(?:https?|file)://"
    rb"|[\w.+-]+@[\w.-]+\.[a-z]{2,}|[a-z]:[\\/]|/(?:home|users|mnt|root|tmp)/"
    rb"|git_sha|[a-f0-9]{40}\b|api[_-]?key|authorization|password|bearer\s|sk-[a-z0-9_-]{16,}",
    re.IGNORECASE,
)

README = """# Evidence for review

This supplement lets readers trace selected manuscript statements to archived
tables. All CSV and Parquet files are byte-for-byte copies. `records.json`
lists run identifiers and units where supplied. The hosted replication gap
and S12 endpoint entries also retain their captions. `excerpts.json` collects
selected fields and passages from the archival audit, measurement notes,
replication events, initial local Qwen Instruct manifest and follow-up report.
The two untracked entries document what the commit alone cannot recover.
They do not date the creation of the files. Source revision identifiers are omitted.
`SHA256SUMS` lists the SHA-256 digest of every other file in the archive.

**Read the local last-band G values as descriptive point estimates only.**
The files preserve archival intervals and flags for audit. In S9–S11 and their
S13 copies, disregard `G_lo`, `G_hi`, `ci_excludes_0` and any inferential
interpretation of `sign` or `identified`. The historical resampling procedure
could count repeated draws of one initial text as different texts. It could
therefore return numerical bounds even without a between-text comparison.
For OLMo DPO NF4, `last_band_G` is NA in both spaces. No between-text pairs
were observed. Ignore the numerical endpoints in these rows. Treat all
missing estimates as unavailable and never substitute zero. Leave-one-text-out
rows show sensitivity to individual texts and cannot validate interval coverage.

## How to read the tables

1. **Earlier controls.** S2 gives temperature-specific repetition statistics.
   The historical name `fixed_point` refers to an operational detector.
   S3 records the stability and validation checks on candidate states.
   S4 reports degeneracy and the displacement exponent on eligible trajectories.
   Read `alpha_defined` alongside `n_clean`. These checks do not establish
   semantic states or a temperature transition. For calibration, see the S1
   reference and caption in `excerpts.json`. The historical caption uses
   “exceeds” loosely. The implemented trigger includes equality at 0.083.
   The S5 plan also specifies the late Jaccard criterion for the hosted panel.

2. **Hosted data.** S5 and S6 describe the earlier panel, generated under
   `s5-lock-occupancy-20260905T164327Z-6780902f` with reused trajectories.
   S6 adds an embedding space to that panel. The separate
   `occupancy-replication/` panel comes from
   `s5-lock-occupancy-repl-20260907T091450Z-e8452acb`.
   Use `domain_separation_last_band.csv` in each panel for its three estimates.
   The `_vs_archival` file places these estimates side by side. Read the
   corresponding per-band pair counts, distance matrix and replication
   `missing_data.csv` before interpreting the gaps. A completed trajectory
   can lack the final chunk. The matrices are symmetric. Each off-diagonal
   pair appears twice. Hosted gaps compare between-text and within-text
   cosine distances on observed matched chunks. Use the replication ranges
   only to describe sensitivity to trajectory reweighting. The archival
   vectors are unavailable. Embedding the same
   trajectories in several spaces supplies no independent trajectory replicates.
   The first panel's `lock_rate_by_seed.csv` includes paired narratives.
   Use `role=domain` for the reported count. `excerpts.json` retains the
   Clopper–Pearson interval under the historical common-probability,
   independent Bernoulli assumption. The fixed prompt design does not ensure
   that assumption. The `love` s1 records in the same JSON file belong to
   the replication. They document the two problematic joins and one finish
   record for a trajectory retained in the last band.

3. **Local data.** S9 covers Qwen, S10 covers OLMo and S11 covers Ministral
   and Gemma. Start with `generate_status/generate_status.csv` for planned,
   completed and failed counts. Use the planned total as the completion
   denominator. Resumption can create multiple finish events. Use
   `gt_last_band/gt_last_band.csv` for `n_traj_lock_table`, `n_confirmed_lock`,
   `n_confirmed_escape` and the available within-text and between-text pairs.
   These counts can involve different subsets. Check trajectory IDs and
   event times in `locks/persistence_locks_all.csv`, one embedding space at
   a time. Avoid counting a trajectory again for each space. The `loo/` rows
   give the recorded sensitivity checks. Keep checkpoints, precision settings
   and representation spaces separate. A distance gap cannot establish
   recovery of information from the original prompt.

4. **Long continuations.** Open `stage-12/tau_escape/tau_escape.data.parquet`
   in a Parquet reader. The eight rows follow selected early locks in two
   families. The absolute clock starts at the first generated token of the
   initial series. A turnover is W = 4,096 tokens. The operational confirmation
   rule counts three consecutive chunk rows of 1,024 tokens each. The plan
   described three turnovers, a longer interval. The table uses the chunk
   rule. Check `tau_lock`, `tau_escape`, `t_min_turnovers`, `censored` and
   `confirmed_escape_through_tmin` together. A blank escape time with
   censoring indicates no confirmed escape through the observed endpoint.
   Selection and right censoring preclude interpreting this count as a
   population escape rate or evidence of permanence. Match `degeneracy_run_id`
   to `chunks/<degeneracy_run_id>.parquet`. The `looping` column records each
   extension chunk's flag. These files start their own clock at the beginning
   of the extension. The two late excerpts in `excerpts.json` are short
   illustrations from the report. Match them by `cell` in the endpoint table.

5. **Synthesis.** S13 (`s13-paperb-synthesis-20261107T085555Z-c0f6b853`)
   assembles earlier tables. Follow `source_artifact` back to each original
   file. The copies add no independent observations. Quarter-level stop
   statistics concern calls and need their own denominators.

## Figures

The two figure data files are `occupancy-replication/domain_separation_vs_turnover.data.parquet`
and `stage-13/tau_escape_s12/tau_escape_s12.data.parquet` under `artifacts/`.
Figure 1 uses the new hosted run listed in `records.json`. A historical
sidecar repeated a note from the earlier panel about reusing four trajectories.
This reuse applies only to the archival panel. Figure 2 reports censoring.
The eight end markers do not represent observed events.

## Reproducibility limits

Packaging copies existing results without generating trajectories, embedding
text, estimating parameters or rerunning the analyses. This is a table audit.
The archive omits prompts, full generations, raw requests, complete event logs,
model weights, embeddings, code and full run manifests. It cannot reconstruct
the generation process, recover missing observations, regenerate uncertainty
estimates or establish independent replication. Historical outputs retain
their original labels even where the interpretation above is narrower.
"""


def checksums(files: dict[str, bytes]) -> bytes:
    return "".join(
        f"{hashlib.sha256(data).hexdigest()}  {name}\n" for name, data in sorted(files.items())
    ).encode()


def json_bytes(data: object) -> bytes:
    return (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode()


def excerpts(original: dict[str, bytes]) -> bytes:
    """Project reviewed fields and text from pinned records. Line numbers are one-based."""
    events = original[EVENTS].splitlines()
    common = ("run_id", "trajectory_id", "event", "generated_tokens")
    fields = {
        700: (*common, "step", "tokenizer_roundtrip_ok"),
        710: (*common, "step", "tokenizer_roundtrip_ok"),
        857: (*common, "status", "n_chunks", "roundtrip_failures"),
    }
    joins = []
    for line, keys in fields.items():
        event = json.loads(events[line - 1])
        joins.append({"line": line, **{key: event[key] for key in keys}})
    report = original[FOLLOWUP_REPORT].decode().splitlines()
    s1 = json.loads(original[S1])
    qwen = json.loads(original[QWEN])
    paths = {"?? docs/stages/stage-9/", "?? src/semantic_afterlife/analysis/persistence.py"}
    untracked = [line for line in qwen["git"]["status"].splitlines() if line in paths]
    if set(untracked) != paths:
        raise ValueError("The cited S9 manifest entries are missing.")
    return json_bytes(
        {
            "S1 reference, block fill and degeneracy, lines 7-8": original[REFERENCE]
            .decode()
            .splitlines()[6:8],
            "S1 degeneracy metadata": {key: s1[key] for key in ("run_ids", "caption")},
            "S5 plan, lines 86-87": original[HOSTED_RULE].decode().splitlines()[85:87],
            "S5 archival headline audit, lock": json.loads(original[LOCK_AUDIT])["lock"],
            "S5 replication, love s1, selected event fields": joins,
            "S9 initial local Qwen Instruct, selected manifest fields": {
                "run_id": qwen["run_id"],
                "git.dirty": qwen["git"]["dirty"],
                "git.status (excerpt)": untracked,
            },
            "S12 plan, lines 14-17": original[FOLLOWUP_PLAN].decode().splitlines()[13:17],
            "S12 report, late excerpts, lines 143 and 149": {
                "mb-physics-s1": report[142].split("late: ")[1],
                "mb-physics-s2": report[148].split("late: ")[1],
            },
        }
    )


def collect() -> dict[str, bytes]:
    """Accept only the reviewed snapshot. Never discover files by walking a directory."""
    original: dict[str, bytes] = {}
    packaged: dict[str, bytes] = {"README.md": README.encode()}
    index: dict[str, object] = {}
    for table in TABLES:
        name = f"artifacts/{table}"
        meta = name.removesuffix(".data.parquet").removesuffix(".csv") + ".meta.json"
        for path in (name, meta):
            original[path] = (ROOT / path).read_bytes()
        packaged[name] = original[name]
        info = json.loads(original[meta])
        fields = ["run_ids", "units"]
        if table in (
            "stage-12/tau_escape/tau_escape.data.parquet",
            "occupancy-replication/domain_separation_last_band.csv",
        ):
            fields.append("caption")
        index[name] = {key: info[key] for key in fields}

    for run in CHUNK_RUNS:
        path = f"runs/s12/{run}/data/degeneracy_per_chunk.parquet"
        original[path] = (ROOT / path).read_bytes()
        name = f"chunks/{run}.parquet"
        packaged[name] = original[path]
        index[name] = {"run_ids": [run]}
    for path in EXCERPT_SOURCES:
        original[path] = (ROOT / path).read_bytes()
    if hashlib.sha256(checksums(original)).hexdigest() != REVIEWED_INPUTS:
        raise ValueError("The paper evidence changed. Review the exact inputs before packaging.")
    packaged["excerpts.json"] = excerpts(original)
    packaged["records.json"] = json_bytes(index)
    for name, data in packaged.items():
        if UNSAFE.search(name.encode()) or UNSAFE.search(data):
            raise ValueError(f"Possible identifying or private information in {name}")
    packaged["SHA256SUMS"] = checksums(packaged)
    return packaged


def package(output: Path) -> None:
    """Store deterministic entries, independent of host timestamps and compression versions."""
    if output.suffix.lower() != ".zip" or output.is_symlink():
        raise ValueError("Choose a regular .zip output path.")
    files = collect()
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_STORED) as archive:
        for name, data in files.items():
            entry = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = (stat.S_IFREG | 0o644) << 16
            archive.writestr(entry, data)

    with zipfile.ZipFile(buffer) as archive:
        if archive.namelist() != list(files) or any(
            archive.read(name) != data for name, data in files.items()
        ):
            raise ValueError("The archive failed verification.")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(buffer.getvalue())


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT)
    output = parser.parse_args().output
    package(output)
    print(f"Wrote {output} (SHA-256 {hashlib.sha256(output.read_bytes()).hexdigest()})")


if __name__ == "__main__":
    main()
