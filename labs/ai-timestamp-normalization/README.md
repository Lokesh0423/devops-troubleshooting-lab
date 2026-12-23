# Normalize incident timestamps before summarizing

The recovery timestamp said 10:03 and the alert said 09:00. They looked 63 minutes apart. The recovery timestamp was UTC+1, so the actual gap in this synthetic fixture was three minutes.

The lab normalizes the offsets before preparing the timeline for an AI-assisted review. The check placed the alert first and rejected a timestamp without an offset. It used synthetic data, called no model, and does not correct clock skew or verify incident causality.

Run `node check.cjs`. Expected order: alert at 09:00 UTC, then recovery at 09:03 UTC. The negative fixture must reject a timestamp without an offset.
