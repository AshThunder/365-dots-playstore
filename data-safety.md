# Data safety

These are the answers for **Policy and programs > App content > Data safety** for 365 Dots. Play Console wording may differ slightly.

| Form question | Answer |
| --- | --- |
| Does your app collect or share any of the required user data types? | **No** |
| Collected data types | **None.** The remaining data-type questions should be hidden after answering No. |
| Shared data types | **None** |
| Is all of the user data collected by your app encrypted in transit? | **Not applicable.** The app transmits no data and has no internet permission. Do not claim that data is encrypted in transit. |
| Do you provide a way for users to request that their data is deleted? / Account deletion | **Not applicable / no developer-side deletion mechanism needed.** There are no accounts and the developer holds no user data. All data is on the device. Users can clear the app's data in Android settings, or uninstall the app to remove it. |
| Does your app let users create an account? | **No**, if asked. My app does not allow users to create an account. |
| Account deletion URL | **Not required**, because there are no accounts. |
| Independent security review (optional) | **Leave unchecked** |
| Unified Payment Interface (optional, if shown) | **Leave unchecked** |

## Why the answer is No

- The app is 100% offline, with no internet permission, ads, analytics, crash reporting or accounts.
- Reading progress, favorites, notes and prayers, and settings are stored only locally. Google's definition excludes data that is processed only on the device and not sent off the device.
- The optional JSON backup is exported by the user to a location they choose in the system file picker. This is a user-initiated transfer.
- Sharing a verse as text or an image happens only when the user chooses to share it and selects the receiving app.
- The release manifest sets `allowBackup="true"`. Android may therefore include app data in the user's own Android system backup if the user has enabled it. The operating system handles this; the developer does not receive the data. The [privacy policy](privacy-policy.md) mentions it.

## Related declaration

**Advertising ID:** No, the app does not use an advertising ID.

## Future updates

Revisit this form if an update adds internet access, ads, analytics, crash reporting, accounts or any SDK that sends data off the device.

Source: [Google Play Help: Provide information for Google Play's Data safety section](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en)
