# -*- coding: utf-8 -*-
"""Step 5.6: Claude's draft of where each proposed skill sits (core or
occupations). No model call. Every row is a draft for the owner's ruling in
Step 6.

Rules (written here before the script was first run on 2026-12-16, then
copied into 04-proposals.md):
  R1  a cluster with at least one item from a source labelled `core` is
      drafted as core ("core_by_source"); the occupations whose sources are
      also in the cluster are listed as occupation-specific evidence.
  R2  a cluster without a core item but with items from 3 or more of the 5
      occupations is drafted under those occupations and flagged
      "core_candidate_by_breadth".
  R3  any other cluster is drafted under the occupations of its sources.
  R4  owner's ruling of 2026-12-16 (00-scope.md round 11): among the clusters
      of 2 or more items that hold an educator (2) item and no education
      officer (1) item, Claude flags those not tied to classroom teaching as
      "proposed for education officers (indirect evidence)". Clusters drafted
      as core need no flag. The reading "tied to teaching or not" is Claude's
      and is listed in TEACHING below with a reason.
`unassigned` (DP24) is not counted as an occupation.

Run: python3 -I research/ai-educator/tools/placement_draft.py
Writes out/placement-draft.csv. Standard library only. No network.
"""
import collections
import csv
import hashlib
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "out")
OCC = ["1", "2", "4", "5", "6"]

# Claude's reading (2026-12-16) of the non-core clusters that hold an educator
# item and no education-officer item: True = tied to classroom teaching.
TEACHING = {
    "C011": (True, "ออกแบบและดำเนินการวัดและประเมินผลการเรียนรู้ของผู้เรียน เป็นงานสอนโดยตรง"),
    "C013": (False, "ใช้ AI เพื่อพัฒนาวิชาชีพและเสริมศักยภาพของบุคลากร ไม่ผูกกับการสอนในห้องเรียน"),
    "C015": (True, "วางแผนบทเรียนและจัดการเรียนการสอนโดยใช้ AI เป็นงานสอนโดยตรง"),
    "C017": (False, "ใช้ AI เพื่อการเรียนรู้ทางวิชาชีพอย่างต่อเนื่อง ไม่ผูกกับการสอนในห้องเรียน"),
    "C029": (False, "ใช้ AI ส่งเสริมการเรียนรู้ระดับองค์กร ไม่ผูกกับการสอนในห้องเรียน"),
    "C036": (True, "วิเคราะห์หลักฐานการเรียนรู้และให้ข้อมูลป้อนกลับแก่ผู้เรียน เป็นงานสอนโดยตรง"),
}


def main():
    with open(os.path.join(OUT, "proposals.csv"), encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    out = []
    used = set()
    for r in rows:
        occ = {x.split(":")[0]: int(x.split(":")[1]) for x in r["occupations"].split("|")}
        present = [o for o in OCC if o in occ]
        if "core" in occ:
            place, basis = "core", "core_by_source"
        elif len(present) >= 3:
            place, basis = "|".join(present), "core_candidate_by_breadth"
        else:
            place, basis = "|".join(present) if present else "unassigned", "occupations_of_sources"
        flag, why = "", ""
        if int(r["size"]) >= 2 and "2" in occ and "1" not in occ:
            if place == "core":
                flag, why = "covered_by_core", ""
            else:
                tied, why = TEACHING[r["cluster_id"]]
                used.add(r["cluster_id"])
                flag = "not_proposed_tied_to_teaching" if tied else "proposed_indirect_evidence"
        out.append([r["cluster_id"], r["name_th"], r["name_en"], r["size"], r["n_independent_sources"],
                    r["default_rule"], r["occupations"], place, basis, "|".join(present), flag, why,
                    "claude-fable-5-2 (in session), draft"])
    if used != set(TEACHING):
        raise SystemExit("TEACHING does not match the clusters that need a reading: %s" % sorted(used ^ set(TEACHING)))
    dest = os.path.join(OUT, "placement-draft.csv")
    with open(dest, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["cluster_id", "name_th", "name_en", "size", "n_independent_sources", "default_rule",
                    "occupations", "draft_place", "draft_basis", "occupations_with_own_source",
                    "education_officer_flag", "flag_reason_th", "drafted_by"])
        w.writerows(out)
    for label, sel in (("clusters with 2 or more items", [o for o in out if int(o[3]) >= 2]),
                       ("single-item clusters", [o for o in out if int(o[3]) == 1])):
        print(label, len(sel))
        print("  draft basis:", dict(collections.Counter(o[8] for o in sel)))
        print("  education officer flag:", dict(collections.Counter(o[10] or "none" for o in sel)))
        c = collections.Counter()
        for o in sel:
            for p in o[7].split("|"):
                c[p] += 1
        print("  draft place (a cluster under several occupations is counted in each):", dict(sorted(c.items())))
    print("wrote out/placement-draft.csv | sha256", hashlib.sha256(open(dest, "rb").read()).hexdigest())


if __name__ == "__main__":
    main()
