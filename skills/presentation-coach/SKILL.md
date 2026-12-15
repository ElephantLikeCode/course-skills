---
name: presentation-coach
description: Rehearse assigned slides, make a script sound natural, shorten it without changing claims or compare recordings against a time budget. Use for speaker notes, pacing, retakes and subtitles.
---

# Presentation Coach

Use the speaking language the task requires. When shortening an existing script, keep its language unless the learner requests a change. For coaching, follow the learner's language preference or use the language of the current request. Keep coaching notes separate from words to say. Match the task to the evidence. A slide deck supports script work, a timed rehearsal supports pacing, and audio is needed to judge stress, clarity or clipped words.

## Before recording

- Identify the speaker's slide range, time allowance and handoffs. Preserve the displayed slide numbers if they differ from PDF pages. If only a group limit is given, label any proposed split as a suggestion.
- For each assigned slide, find the point to make, the evidence on screen and the bridge to the next speaker or slide. Keep numbers, denominators, caveats and who did what faithful to the source. Flag a conflict between script and slide before choosing a claim.
- Split long sentences at natural pauses. Say how to read difficult symbols if useful. If asked to cut a demo, remove only the specified material and repair dangling references. Keep its evidence or conclusion unless the learner asks to change it.
- Balance sections using recorded speaking time, including switchovers that count against the limit. If only a script exists, mark times as estimates and name the pace assumption. Prefer a timed read by the actual speaker. Never manufacture clip timestamps from a word count.

## Review takes

Compare the same passage across takes. Cite the slide, take and time range for each recommendation. Prefer complete, accurate delivery with a clean transition. A later take can break a tie. Listen across joins for cut syllables, repeated words, changes in emphasis and sudden level shifts. With timestamps alone, leave these checks open.

Recommend the smallest repair that preserves the point. Try a usable alternate take first. If a sentence needs recording again, give the replacement line, the cue immediately before it and the line to resume on. Recalculate the affected time. Keep other speakers' sections intact.

If the user wants a video edit, keep originals and inspect the clean cut before producing a separate captioned copy. Align captions to the final audio and verify terms, numbers, slide changes and both ends of each splice. State which checks actually ran. A coaching request by itself calls for recommendations only.

## Optional timing check

For measured hard cuts, run `python scripts/timing.py PLAN.json` from this skill's directory. Use a separate plan per allowance. List required parts in delivery order, including any timed transition. Split a slide into named parts to catch a missing caveat. Supply only selected clips in playback order. Use each JSON field once. A duplicate time limit or clip endpoint makes the plan ambiguous. Each take ID identifies one recording and each interval uses start-inclusive, end-exclusive integer milliseconds on that recording.

```json
{
  "budget_ms": 30000,
  "required": ["2.result", "2.limit"],
  "clips": [
    {"part": "2.result", "take": "A", "start_ms": 2000, "end_ms": 18000}
  ]
}
```

The example has 16 seconds selected and a missing limitation. The script flags reused source intervals by default. If the plan deliberately replays material with hard cuts, use `--count-replays`. Count each playback in full and review the listed joins. The remaining 14 seconds are provisional. The script checks the declared parts and summed intervals. It cannot hear omissions inside a clip, infer undeclared pages or account for crossfades. Check the rendered duration separately. Exit 0 means the declared plan fits, 1 flags missing parts or excess time, and 2 indicates invalid input.
