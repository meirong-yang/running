# Garmin training and recovery sync

This project is a read-only starter for collecting Garmin Connect training and recovery data.

## Privacy first

This repository may be public. **Never commit Garmin passwords, authentication tokens, health data, sleep records, heart-rate data, or GPS tracks.** The workflow below stores its output as a private GitHub Actions artifact rather than committing it to the repository. Review repository visibility and artifact access before use.

## Authentication setup

The collector uses the community-maintained `garminconnect` Python package; it is not an official Garmin API. Garmin sign-in, MFA, and token creation must be completed by you on a trusted device. Do not send your password or token to ChatGPT.

After creating a valid token store using the package's documented login flow, place its JSON content into a GitHub Actions repository secret named `GARMINTOKENS_JSON`. The workflow writes that secret to the runner at runtime and does not print it.

## Run

Open the repository's Actions tab and run **Garmin daily sync** manually. The schedule is 06:00 China Standard Time (22:00 UTC on the previous day).

The workflow uploads a dated JSON artifact. The first run is a connectivity test; API fields can vary by Garmin account, device, and package version.
