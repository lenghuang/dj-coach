# Day 4

December 9th, 2026

# Description

I feel like the problem with genre tagging with ML is that people have different opinions on what the boundaries of a genre are so its hard to get accurate labels

but I wanted to see if it’s easier maybe to define more objective components, like, this is definitively a 4 on the floor house drum, or a 2 step garage drum. Or maybe for synths this is like definitively like a saw wave vs more of horn. Or even like vocals (korean vs Portuguese vs ukgrime accent?)

i feel like those are a bit easier to make like definitive truth labels for

And then use those tags to make a playlist (give me all 4 on the floor synths with Korean vocals —> sawadika) idk lmao.

Below is an AI generated vision doc. I tried a few github repos and also some jupyter notebooks to no success.

# Reference-Driven Music Discovery

## Product Direction & MVP Proposal

**Status:** Proposed direction
**Project type:** Local-first DJ music intelligence and discovery
**Initial library:** Approximately 1,800 tracks
**Primary goal:** Help DJs discover, categorize, and organize music based on its actual sonic characteristics rather than relying on conventional genre classification.

---

# 1. Problem Statement

Existing music classification tools attempt to assign genres, moods, and other semantic labels to tracks automatically.

While useful, these systems have a fundamental limitation: **musical genres are not objective ground truth.**

Different DJs interpret genre boundaries differently. A track might be classified as tropical house by one model, Afro house by another, or simply house by a DJ. Similarly, genres like bassline, trap, speed garage, and UK garage have overlapping sonic characteristics but distinct musical identities.

The problem becomes especially apparent when dealing with niche genres, regional styles, and music that doesn't fit neatly into established taxonomies.

For this project, automatically assigning conventional genre labels should not be the primary objective.

Instead, the goal is to build a system that understands music through its underlying sonic characteristics and allows DJs to organize their libraries according to their own musical vocabulary.

## Core philosophy

> Measure the music objectively where possible. Describe it with specialized detectors where necessary. Let the DJ define what those descriptions mean.

Rather than asking:

- Is this track speed garage?
- Is this track Afro house?
- Is this track bassline?

We want to answer questions such as:

- Does this track have a two-step drum pattern?
- Does it have swung percussion?
- Is the bassline syncopated?
- Are there Korean vocals?
- Does it contain brass-like or saw-like timbres?
- Does its energy increase throughout the track?

These characteristics can then be combined into user-defined collections.

For example:

`Four-on-the-floor + Korean vocals + Saw-like synths`

could become a personalized collection named `Sawadika`.

The system should not need to understand or agree with the DJ's naming conventions.

---

# 2. Existing Work

The project already has a working local audio-analysis pipeline.

Three Jupyter notebooks currently cover experiments involving:

- Audio loading and preprocessing.
- RMS energy.
- Frequency-band energy.
- Spectral centroid and other spectral features.
- Onset density and rhythmic measurements.
- Early, middle, and late track comparisons.
- CLAP experimentation.
- Audio embeddings.
- Clustering and similarity exploration.

The pipeline runs locally on an Apple Silicon M4 Pro Mac using Python 3.12.

## Current limitations

The existing features are useful but are primarily low-level measurements.

For example:

- `bass_rms_early`
- `bass_rms_middle`
- `spectral_centroid`
- `onset_density`

These measurements describe properties of the audio signal, but they do not directly describe musical characteristics in a way that is useful for DJ discovery.

A DJ is unlikely to search for tracks with a particular RMS value.

They are more likely to search for:

- Rolling basslines.
- Four-on-the-floor drums.
- Swing-heavy percussion.
- Prominent sub-bass.
- Sparse vocals.
- Bright saw-like synths.

The missing component is a layer that translates low-level measurements into interpretable musical descriptors.

**The existing notebooks should be treated as the foundation, not discarded or rewritten.**

## Lessons from existing tools

Vibechek and other DJ-library analysis projects demonstrate that bulk audio analysis and automatic classification are practical.

However, their reliance on predefined genre taxonomies illustrates the limitations of conventional genre classification.

The project should borrow useful implementation ideas and established audio models where appropriate, without making any particular DJ application or genre classifier a core dependency.

---

# 3. Product Concept: Reference-Driven Music Discovery

The proposed MVP is a reference-track-driven discovery system.

Instead of requiring users to manually define every attribute or label thousands of tracks, users provide a small number of representative tracks.

The system analyzes those tracks, identifies common characteristics, and retrieves similar tracks from the user's library.

The user then reviews the suggestions and provides feedback.

This creates an iterative discovery process.

## Example workflow: Discovering Speed Garage

### Step 1: Select representative tracks

The DJ selects 5–10 tracks that they consider quintessential speed garage.

These tracks become the reference set for a collection.

### Step 2: Analyze the reference set

The system extracts relevant audio characteristics:

- Kick placement.
- Drum pattern.
- Swing ratio.
- Bass prominence.
- Bassline rhythmic activity.
- Tempo.
- Percussion density.
- Timbre characteristics.

### Step 3: Identify common characteristics

The system compares the reference tracks and identifies recurring characteristics.

For example:

| Characteristic         | Observed frequency |
| ---------------------- | -----------------: |
| Two-step-like rhythm   |                5/5 |
| Syncopated bass        |                4/5 |
| Swing-heavy percussion |                4/5 |
| Tempo around 130 BPM   |                3/5 |
| Reese-like bass timbre |                2/5 |

These are candidate characteristics, not definitive genre rules.

The system should distinguish between defining characteristics and incidental similarities.

For example, tempo may vary significantly across the reference tracks, suggesting it should not be heavily weighted.

### Step 4: Retrieve similar tracks

The system searches the remaining music library and ranks tracks based on their similarity to the reference set.

Candidate retrieval should combine:

1. Audio embedding similarity.
2. Similarity across interpretable audio descriptors.
3. Rhythmic and structural similarity.

### Step 5: Collect feedback

The DJ reviews suggested tracks and marks them:

- Yes: belongs in this collection.
- No: does not belong.
- Unsure: needs further review.

This feedback helps refine the collection.

For example, rejecting a track with a similar bassline but a four-on-the-floor rhythm could indicate that rhythmic identity matters more than bass similarity.

### Step 6: Save the collection

The resulting collection can be saved and reused.

The DJ can continue adding examples and refining the collection over time.

---

# 4. Audio Attribute Architecture

The system should distinguish between three layers of information.

## Layer 1: Raw audio measurements

These are measurable properties extracted directly from the audio signal.

Examples:

| Measurement        | Description                             |
| ------------------ | --------------------------------------- |
| RMS energy         | Signal amplitude over time              |
| Spectral centroid  | Center of spectral energy               |
| Sub-bass energy    | Energy in a defined low-frequency range |
| Onset density      | Detected transient events per second    |
| Spectral bandwidth | Distribution of spectral energy         |
| Tempo              | Estimated rhythmic periodicity          |
| Kick events        | Estimated kick locations                |
| Vocal activity     | Estimated vocal presence over time      |

These measurements should be reproducible and independently versioned.

## Layer 2: Interpretable musical descriptors

These are higher-level characteristics derived from measurements or specialized models.

### Rhythm and drums

- Four-on-the-floor.
- Two-step-like rhythm.
- Breakbeat.
- Half-time.
- Swing-heavy percussion.
- Straight percussion.
- Kick regularity.
- Snare placement.
- Hi-hat density.
- Syncopation.

### Bass

- Sub-bass prominence.
- Rolling bassline.
- Syncopated bassline.
- Sustained bass.
- Reese-like bass.
- Modulated bass.
- Bassline rhythmic density.

### Vocals

- Vocal presence.
- Vocal density.
- Spoken versus sung.
- Rap versus melodic singing.
- Language identification.
- Korean vocals.
- Portuguese vocals.
- English vocals.

### Timbre and instrumentation

- Saw-like.
- Brass-like.
- Pluck-like.
- Pad-like.
- Bell-like.
- Bright versus dark timbre.
- Sharp versus gradual attack.
- Static versus modulated sound.

### Energy and arrangement

- Energy level.
- Energy progression.
- Percussion density.
- Vocal entry.
- Drop detection.
- Breakdown detection.
- Intro length.
- Outro length.

Not all descriptors are equally objective.

For example, frequency-band energy is directly measurable, while "rolling bassline" requires an operational definition involving rhythmic and temporal characteristics.

The system should document this distinction rather than presenting all attributes as equally certain.

## Layer 3: User-defined collections

This layer contains the DJ's own terminology and organization.

Examples:

- Speed Garage.
- UKG.
- Bassline.
- Afro House.
- Tropical House.
- Sawadika.
- Peak-Time.
- Warm-Up.

Collections should be independent of the underlying audio-analysis implementation.

A track can belong to multiple collections.

A user should be able to rename, redefine, or delete a collection without reprocessing the audio.

---

# 5. From Low-Level Features to Musical Descriptors

An important development objective is to make existing measurements more useful.

For example:

| Existing measurement            | Potential derived descriptor    |
| ------------------------------- | ------------------------------- |
| Bass RMS                        | Bass prominence                 |
| Bass RMS / overall RMS          | Relative bass prominence        |
| Bass energy over time           | Bass consistency or progression |
| Onset density                   | Rhythmic activity               |
| Kick events per bar             | Kick regularity                 |
| Kick positions relative to beat | Kick pattern                    |
| Spectral centroid               | Spectral brightness             |
| Spectral changes over time      | Timbre evolution                |
| Vocal activity                  | Vocal density                   |

Some characteristics will require entirely new detectors.

For example, rolling bass cannot be reliably inferred from bass RMS alone. It requires examining the timing, repetition, and movement of bass events.

The system should preserve the original measurements so that derived descriptors can be improved later.

---

# 6. Reference-Based Retrieval

The initial retrieval system should combine three approaches.

## A. Audio embedding similarity

Use existing audio embeddings to retrieve tracks that sound similar to the reference examples.

Advantages:

- Captures broad sonic similarity.
- Can identify unexpected relationships.
- Requires relatively little manual feature engineering.

Limitations:

- Similarity does not explain why two tracks are similar.
- Embeddings may prioritize production style, instrumentation, or broad genre characteristics.
- Similarity scores are not probabilities of belonging to a collection.

Embeddings should be one source of evidence, not the entire retrieval system.

## B. Interpretable descriptor similarity

Compare tracks using extracted musical descriptors.

Examples:

- Kick-pattern similarity.
- Swing similarity.
- Bass prominence.
- Rhythmic density.
- Vocal characteristics.
- Timbre similarity.

This makes retrieval more explainable.

The system should ideally show why a candidate was recommended.

## C. Feedback-based refinement

Use accepted and rejected tracks to improve ranking.

The first implementation does not require sophisticated machine learning.

A simple weighted similarity function is sufficient:

\[
S(t) = \sum_i w_i \cdot \operatorname{similarity}(f_i(t), R_i)
\]

Where:

- \(t\) is the candidate track.
- \(f_i(t)\) is one of its descriptors.
- \(R_i\) is the reference-set profile for that descriptor.
- \(w_i\) is the importance assigned to that descriptor.

Weights can initially be derived from reference consistency or manually adjusted.

Later, accepted and rejected examples could support a more sophisticated ranking model.

---

# 7. Validation Strategy

The project should avoid requiring a manually labeled dataset of the entire music library.

Instead, validation should be specific to each attribute.

## Directly measurable properties

Examples:

- RMS energy.
- Spectral centroid.
- Frequency-band energy.
- Spectral bandwidth.

Validation approach:

- Mathematical tests.
- Synthetic signals with known frequencies and amplitudes.
- Regression tests.

Traditional human labeling is generally unnecessary.

## Structured musical properties

Examples:

- Kick detection.
- Four-on-the-floor.
- Two-step-like patterns.
- Swing.
- Syncopation.

Validation approach:

1. Generate synthetic drum patterns with known event positions.
2. Verify that detectors recover those events.
3. Introduce controlled variations.
4. Test on real music.
5. Manually inspect a small reference set.

Synthetic data validates the detector under controlled conditions but does not guarantee real-world performance.

## Semantic and perceptual properties

Examples:

- Vocal language.
- Rap versus singing.
- Brass-like versus saw-like timbre.
- Rolling bass.

Validation approach:

- Small human-labeled reference sets.
- Known-language audio examples.
- Listening-based evaluation.
- Model comparisons where appropriate.

## Golden evaluation set

Start with approximately 50–100 representative tracks.

Include:

- Clear examples.
- Ambiguous examples.
- Different production styles.
- Different tempos.
- Tracks with changing arrangements.
- Difficult cases likely to confuse detectors.

Label relevant segments rather than necessarily assigning one label to an entire track.

Allow `unknown` and `ambiguous` rather than forcing every observation into a category.

This dataset becomes a regression test suite for future detector improvements.

---

# 8. Segment-Level Analysis

Musical characteristics often change throughout a track.

A track might have:

- A breakbeat intro.
- A four-on-the-floor drop.
- A vocal breakdown.
- A different drum pattern in the outro.

Therefore, attributes should eventually be stored at the segment level.

Example:

| Segment   | Rhythm            | Vocal activity |
| --------- | ----------------- | -------------- |
| 0:00–0:32 | Breakbeat         | None           |
| 0:32–1:04 | Four-on-the-floor | None           |
| 1:04–1:36 | Four-on-the-floor | Korean vocals  |
| 1:36–2:08 | Four-on-the-floor | Korean vocals  |

This enables more expressive queries.

For example:

- Find tracks with Korean vocals during the drop.
- Find tracks with instrumental intros and four-on-the-floor drops.
- Find tracks whose outro has a consistent two-step pattern.

The initial MVP can use fixed windows or existing phrase information. More sophisticated segmentation can come later.

---

# 9. Data Architecture Principles

The underlying data model should preserve measurements, derived attributes, and collections independently.

A conceptual structure:

```text
Track
  ├── Audio metadata
  ├── Audio measurements
  ├── Embeddings
  ├── Segment observations
  └── Derived attributes

Reference Collection
  ├── Name
  ├── Reference tracks
  ├── Accepted tracks
  ├── Rejected tracks
  ├── Descriptor profile
  └── Retrieval configuration
```

An example derived observation:

```python
{
    "track_id": "abc123",
    "segment_start": 32.0,
    "segment_end": 64.0,

    "attribute": "four_on_the_floor",
    "value": True,

    "confidence": 0.91,
    "coverage": 0.94,

    "method": "kick_pattern_detector_v1"
}
```

The numbers are illustrative.

Important distinctions:

- `confidence`: confidence in the detector's output.
- `coverage`: how consistently the attribute appears across the segment.
- `method`: which detector produced the result.
- `segment_start` and `segment_end`: where the observation applies.

Confidence should only be treated as a calibrated probability if it has actually been calibrated.

Raw measurements should never be overwritten by derived interpretations.

---

# 10. MVP Scope

The MVP should focus on one collection and one successful discovery workflow.

## Primary objective

Allow a DJ to select five to ten reference tracks and discover additional tracks in their library that genuinely fit the same musical identity.

The MVP succeeds if it can surface 10–20 useful tracks that the DJ might not have found as easily through manual browsing.

## Milestones

### Milestone 1: Reference selection

- Reuse existing Rekordbox library ingestion.
- Allow selection of five to ten tracks.
- Store them as a reference collection.

### Milestone 2: Reference analysis

- Reuse existing DSP measurements.
- Reuse available audio embeddings.
- Generate a comparison report.
- Identify characteristics shared by the references.

### Milestone 3: Interpretable descriptors

Initially implement only three to five useful descriptors.

Recommended starting candidates:

- Kick-pattern characteristics.
- Swing.
- Bass prominence.
- Bassline rhythmic activity.
- Vocal presence.

### Milestone 4: Candidate retrieval

- Rank tracks using embedding similarity.
- Rank tracks using interpretable descriptor similarity.
- Combine the scores.
- Show explanations for recommendations.

### Milestone 5: Human feedback

- Accept.
- Reject.
- Unsure.

Use feedback to refine rankings.

### Milestone 6: Save collections

- Save reference tracks.
- Save accepted and rejected examples.
- Save descriptor
