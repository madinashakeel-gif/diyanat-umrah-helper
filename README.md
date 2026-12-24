# Diyanat Umrah Helper & SAR Calculator

A free, lightweight Chrome extension from [Diyanat Travels](https://www.diyanattravels.com/), a licensed travel agency in Wah Cantt, Pakistan (Government licence DTS-12187). It helps pilgrims and families plan Umrah: convert Saudi Riyals and Pakistani Rupees, tick off a packing and documents checklist, and open Diyanat Travels pages and contact numbers in one click.

The extension works fully offline, collects no personal data, and asks only for the `storage` permission.

## Features

- **SAR to PKR calculator (two-way).** Type an amount in Saudi Riyals or Pakistani Rupees and the other side updates instantly.
- **Editable exchange rate.** The default is 76 PKR per 1 SAR. Enter the rate your bank or money changer gives you; it is saved on your device.
- **Quick amounts.** 550 SAR (Visa + Bus), 1,000 SAR, 2,500 SAR and 5,000 SAR.
- **Family estimate.** Choose the number of adults and children to see the total for the whole family in SAR and PKR, based on the per-person amount.
- **Umrah checklist.** 22 practical items in five groups: Documents, Ihram & Clothing, Health & Toiletries, Electronics & Money, and Apps & Contacts. A progress bar shows how ready you are, ticks are saved, and Reset asks for confirmation.
- **Diyanat quick links.** [Umrah Packages](https://www.diyanattravels.com/umrah-packages/), [Live Umrah Departures](https://www.diyanattravels.com/umrah-packages/departures/), [Hotel Booking](https://www.diyanattravels.com/hotel-booking/), [Group Tickets](https://www.diyanattravels.com/group-tickets/) and [Contact Us](https://www.diyanattravels.com/contact-us/).
- **Contact.** Call 0330-3786333 or 0334-3786333, or [WhatsApp 0334-3786333](https://wa.me/923343786333).

## Install from the Chrome Web Store

Search for "Diyanat Umrah Helper & SAR Calculator" on the Chrome Web Store. *(Add the store link here after publishing.)*

## Install manually (developer mode)

1. Download this repository as a ZIP and unzip it (or clone it).
2. Open `chrome://extensions` in Google Chrome.
3. Turn on **Developer mode** (top right).
4. Click **Load unpacked** and select the folder that contains `manifest.json`.
5. Pin **Diyanat Umrah Helper** from the Extensions (puzzle) menu.

## Project structure

```
manifest.json     Manifest V3 configuration (permission: storage only)
popup.html        Popup layout (three tabs)
popup.css         Styles (brand colour #2B3691)
popup.js          Calculator, checklist and storage logic
icons/            16, 48 and 128 px icons
```

## Privacy

No personal data is collected or sent anywhere. The exchange rate, checklist ticks and family count are stored only in `chrome.storage.local` on your own device. See the [privacy policy](https://www.diyanattravels.com/chrome-extension-privacy/).

## About Diyanat Travels

[Diyanat Travels](https://www.diyanattravels.com/) is a travel agency in Wah Cantt, Pakistan, offering Umrah packages, air tickets, group tickets, visit visas and hotel bookings.

- Website: https://www.diyanattravels.com/
- Phone: 0330-3786333 / 0334-3786333
- WhatsApp: https://wa.me/923343786333
- Office: Basement Amna Arcade, GT Road, Wah Cantt 47020, Pakistan
- Licence: DTS-12187 (Government of Punjab)

## Licence

Released under the MIT Licence. See [LICENSE](LICENSE).
