# Technical Support

## Password Resets
1. Go to the login page and select **Forgot Password**.
2. Enter the email address associated with the account and submit.
3. A reset link is sent by email and expires after 30 minutes.
4. If no email arrives within 5 minutes, check spam/junk folders before contacting support.

## VPN Connection Issues
- Confirm the client is on version 4.2 or later; older versions are no longer supported.
- Verify the correct region endpoint is selected — using the wrong region is the most common cause of connection timeouts.
- If the connection drops repeatedly, switch from UDP to TCP mode in the client's connection settings.
- Corporate firewalls blocking outbound port 1194 (UDP) or 443 (TCP) will prevent the VPN from connecting; ask the customer's IT team to allow these ports.

## Software Installation
- Supported operating systems: Windows 10/11, macOS 12+, and Ubuntu 20.04+.
- Installers require administrator/sudo privileges to complete.
- If installation fails with a "signature verification failed" error, the installer download was likely corrupted — redownload from the official portal rather than a mirrored link.

## Login and Access Issues
- Multi-factor authentication codes are valid for 30 seconds; if codes are consistently rejected, check that the device clock is synced.
- Accounts are locked for 15 minutes after 5 consecutive failed login attempts.
- Single sign-on (SSO) issues are almost always caused by an expired SAML certificate on the customer's identity provider — ask them to check the certificate expiry first.

## When to Escalate
Escalate to engineering if:
- The issue affects multiple customers simultaneously.
- Data appears to be missing or corrupted.
- A workaround exists but the underlying bug has not been filed yet.

## Contact Channels
- Support portal: available 24/7 for ticket submission.
- Live chat: staffed 08:00–20:00 UTC, Monday–Friday.
- Phone support: Priority tier customers only, see services-and-sla.md for response times.
