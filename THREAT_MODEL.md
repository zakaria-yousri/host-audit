# Threat model

## Goal

Compare an explicitly supplied settings snapshot with a small, inspectable policy baseline and give an operator review findings with recommendations.

## Protected assets and boundaries

- Input: a JSON settings snapshot and a JSON policy file supplied by the operator.
- Output: a report containing the device label, collection time, setting values, and recommendations.
- Trust boundary: both JSON inputs are untrusted. The program validates their top-level types and baseline rule structure; values are treated only as data.
- Network and host boundary: the program makes no network connections, reads no live operating-system settings, and changes no device configuration.

## In scope

- Missing settings are `unknown`, not silently passed.
- Boolean checks require actual JSON booleans; integer thresholds reject booleans and strings.
- A screen-lock maximum passes at or below the configured limit.

## Out of scope and limitations

- Collecting evidence from Windows, macOS, Linux, MDM, or endpoint-management APIs.
- Verifying that the snapshot is genuine or current.
- Determining whether a policy is legally or operationally appropriate. The included baseline is an educational example and must be replaced with an approved policy before organizational use.

## Safe operation

Use only snapshots you are authorized to process. Reports may contain device and security posture data; handle them under your organization's policy.
