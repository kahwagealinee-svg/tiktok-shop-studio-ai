# AI Content Quality Control Framework

## Visual Quality
- Verify facial and body consistency.
- Detect anatomical distortions.
- Check hand and finger accuracy.
- Detect unnatural movements.
- Verify lighting and background consistency.

## Product Integrity
- Preserve original product packaging.
- Verify brand logos and labels.
- Check product colours and proportions.
- Detect unintended product modifications.

## Audio Quality
- Verify British English pronunciation.
- Check speech and lip synchronisation.
- Detect unexpected sounds.
- Verify script accuracy.

## Technical Requirements
- Vertical aspect ratio: 9:16.
- Minimum export resolution: 1080p.
- No unintended camera movements.
- No corrupted frames.

## Generation Failure Management
- Identify failed generations.
- Document failure reasons.
- Correct prompts before retrying.
- Avoid unnecessary credit consumption.
- Approve only videos that pass all checks.

## Content Compliance
- Avoid misleading product claims.
- Maintain product representation accuracy.
- Follow applicable advertising policies.

## Review Status
- PASS: Approved for export.
- RETRY: Requires regeneration.
- REJECT: Critical quality failure.
