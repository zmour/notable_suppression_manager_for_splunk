# Notable Suppression Manager for Splunk

**Download:** [notable-suppression-manager-for-splunk_110.tgz](https://github.com/zmour/notable_suppression_manager_for_splunk/releases/latest)

Version 1.1.0 - Author: Ali Zemour (ali.zemour@gmail.com)

ES suppressions are eventtypes named `notable_suppression-*`. Editing one in the UI can drop its expiration, nobody sees how many findings each one hides, and the reason is lost. This app lists every suppression with its expiry, days left, findings hidden, author of the last change and a justification, and renews, edits or disables suppressions while keeping the expiry (`| suppedit`, dry run first).

## Installation
Install from Splunkbase (or *Apps > Install app from file*) on the search head. The app works right after installation: there is nothing to configure, every page detects the data it needs.

Requires **Splunk Enterprise Security** 7.x or 8.x (Splunk Cloud or Enterprise). ES 8 investigations are read and updated through the ES public REST API v2 (`missioncontrol/public/v2`); ES 7 notables through `notable_update`.

## Pages
- **Overview**: flow map authors → suppressions → detections hidden
- **Renew or disable**: edit keeping the expiry, dry run
- **Justifications**: why and who

## How to use it
1. Read the overview: *high* rows have no expiry; *medium* ones expire within 7 days.
2. On *Renew or disable*, pick a suppression and an action, read the plan, then apply.
3. Add the justification and ticket of each suppression.
4. Enable the daily alert.

### Alerting
Every alert ships **disabled**. Open *Settings > Searches, reports, and alerts*, enable the ones you need and add actions:
- **Email**: built in, set the recipients.
- **Microsoft Teams**: use the built-in *Webhook* action with a Teams workflow URL.
- **ServiceNow event or incident**: install the *Splunk Add-on for ServiceNow* and add its *ServiceNow Event Integration* or *ServiceNow Incident Integration* action.

### Requirements and compatibility
Splunk Enterprise 9.2+ and Splunk Cloud Platform. The 3D flow map panel needs Dashboard Studio support for custom visualizations (Splunk Cloud 10.1.2507+ / Enterprise 10.2+); on older versions only that panel stays empty.

### Support
Developer supported. Contact: ali.zemour@gmail.com

## Third-party software
three.js (MIT), see LICENSES/three.js-LICENSE.txt.
Splunk Enterprise SDK for Python (Apache 2.0), vendored in lib/splunklib.

## Release notes

### 1.1.0
- New icons.

## License

Apache-2.0. Bundled libraries keep their own license.
